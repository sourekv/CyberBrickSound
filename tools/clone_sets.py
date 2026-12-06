#!/usr/bin/env python3
"""Copy all sound sets of one module to other modules over USB (the protocol of firmware/include/set_link.h).

  python tools/clone_sets.py read  COM5 sets_copy      # module -> folder (sets_copy/<set>/<file>, default.txt)
  python tools/clone_sets.py write COM6 sets_copy      # folder -> module: it ends with exactly these sets

`write` removes the sets on the module that are not in the folder, writes every file (a file with the same
size and CRC-32 is skipped), and sets the default set. Needs pyserial (pip install pyserial).
Do not run it while a browser tab or a serial monitor holds the port.
"""
import base64, sys, time, zlib
from pathlib import Path

import serial

CHUNK = 3072


class Module:
    def __init__(self, port):
        self.s = serial.Serial(port, 115200, timeout=0.2)
        self.s.dtr = False          # do not reset the Zero when the port opens
        self.s.rts = False
        self.buf = b""
        for _ in range(40):         # the module may be busy for a moment; same as the page's hello retry
            try:
                self.cmd("@hello", 0.8)
                time.sleep(0.5)               # let late answers of the retries arrive; cmd() drops them
                return
            except TimeoutError:
                pass
        raise SystemExit("the module does not answer on " + port)

    def line(self, deadline):
        while time.time() < deadline:
            if b"\n" in self.buf:
                l, self.buf = self.buf.split(b"\n", 1)
                return l.decode("utf-8", "replace").strip()
            self.buf += self.s.read(4096)
        raise TimeoutError

    def cmd(self, text, timeout=6.0):
        self.s.reset_input_buffer()           # late answers of earlier commands must not count as this one's
        self.buf = b""
        self.s.write((text + "\n").encode())
        data = []
        deadline = time.time() + timeout
        while True:
            l = self.line(deadline)
            if not l.startswith("@"):
                continue                      # a log line
            if l == "@ok" or l.startswith("@ok "):
                return data, l[3:].strip()
            if l.startswith("@err"):
                raise RuntimeError(text.split(" ")[0] + ": " + l)
            data.append(l)
            deadline = time.time() + timeout  # a long reply: counts from its last line

    def info(self):
        o = {}
        for kv in self.cmd("@info")[1].split(" "):
            k, _, v = kv.partition("=")
            if k and v:
                o[k] = v
        return o

    def ls(self):
        return [l.split(" ", 2)[2] for l in self.cmd("@ls")[0] if l.startswith("@set ")]

    def files(self, folder):
        out = []
        for l in self.cmd("@files " + folder)[0]:
            if l.startswith("@file "):
                _, n, name = l.split(" ", 2)
                out.append((name, int(n)))
        return out

    def get(self, path):
        for attempt in range(3):
            try:
                d, ok = self.cmd("@get " + path, 20)
                data = b"".join(base64.b64decode(l[3:]) for l in d if l.startswith("@d "))
                size, crc = ok.split(" ")
                if len(data) == int(size) and zlib.crc32(data) == int(crc, 16):
                    return data
            except (ValueError, TimeoutError):
                pass
            print("  " + path + ": damaged, reading again")
        raise SystemExit(path + ": damaged in transfer three times")

    def put(self, path, data):
        self.cmd("@put %d %s" % (len(data), path))
        for i in range(0, len(data), CHUNK):
            self.cmd("@w " + base64.b64encode(data[i:i + CHUNK]).decode())
        self.cmd("@end %08x" % (zlib.crc32(data) & 0xFFFFFFFF), 10)


def read(port, folder):
    m = Module(port)
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    sets = m.ls()
    for st in sets:
        (out / st).mkdir(exist_ok=True)
        for name, size in m.files(st):
            print("read /sets/%s/%s (%d bytes)" % (st, name, size))
            (out / st / name).write_bytes(m.get("/sets/%s/%s" % (st, name)))
    default = m.info().get("default", "-")
    (out / "default.txt").write_text(default + "\n")
    m.cmd("@bye")
    print("read %d sets, default %s" % (len(sets), default))


def write(port, folder):
    src = Path(folder)
    sets = sorted(p.name for p in src.iterdir() if p.is_dir())
    if not sets:
        raise SystemExit("no sets in " + folder)
    default = (src / "default.txt").read_text().strip() if (src / "default.txt").exists() else "-"
    m = Module(port)
    for st in m.ls():
        if st not in sets:
            print("remove /sets/" + st)
            m.cmd("@rm /sets/" + st, 15)
    for st in sets:
        have = dict(m.files(st)) if st in m.ls() else {}
        for f in sorted((src / st).iterdir()):
            data = f.read_bytes()
            path = "/sets/%s/%s" % (st, f.name)
            if have.get(f.name) == len(data):
                try:
                    if m.get(path) == data:
                        print("same " + path)
                        continue
                except SystemExit:
                    pass
            print("write %s (%d bytes)" % (path, len(data)))
            m.put(path, data)
    if default != "-" and default in sets:
        m.cmd("@default " + default)
    m.cmd("@bye")
    print("wrote %d sets, default %s" % (len(sets), default))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("read", "write"):
        raise SystemExit(__doc__)
    (read if sys.argv[1] == "read" else write)(sys.argv[2], sys.argv[3])
