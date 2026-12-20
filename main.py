"""cosag - expose list for Dockerfiles, in Python"""
import sys

NAME = "cosag"
NOUN = "instruction"


def split_units(text):
    units, head, body, cont = [], [], [], False
    for line in text.splitlines(True):
        stripped = line.strip()
        if cont:
            body.append(line)
            cont = stripped.endswith("\\")
            continue
        if not stripped or stripped.startswith("#"):
            if body:
                units.append("".join(body))
                body = []
            head.append(line)
            continue
        if body:
            units.append("".join(body))
        body = head + [line]
        head = []
        cont = stripped.endswith("\\")
    if body:
        units.append("".join(body))
    if head and units:
        units[-1] += "".join(head)
    return units


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def run(args: list[str]) -> int:
    paths = []
    for arg in args:
        if arg.startswith("-") and arg != "-":
            print("%s: unknown option %s" % (NAME, arg), file=sys.stderr)
            return 2
        paths.append(arg)
    if len(paths) != 1:
        print("usage: cosag [options] <file | ->", file=sys.stderr)
        return 2
    try:
        text = read_source(paths[0])
    except OSError as exc:
        print("%s: cannot read %s: %s" % (NAME, paths[0], exc.strerror or exc), file=sys.stderr)
        return 2
    units = split_units(text)
    print("%s: %d %s(s) read from %s" % (NAME, len(units), NOUN, paths[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
