# cosag

A tiny Python checker: case collide for file paths, readable in one sitting.

Case collide checks for file paths (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Setup

```sh
pip install git+https://github.com/gomyx/cosag
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m cosag sample.path
```

From code:

```python
from main import run

code = run(["--json", "sample.path"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--first N` | check only the first N paths |
| `--no-output` | only the exit status matters |
| `--apply` | write fixes to a new file |

## The problem

Case-insensitive file systems make Readme.md and README.md collide. That alone justifies a check. Add the fact that reserved names like CON and NUL cannot be files on Windows.

## Checks

- Symlinks can make two different paths point to one file.
- Unicode file names may be stored in NFC or NFD depending on the OS.
- Windows accepts both slashes but some APIs only one.

## Common questions

**Large inputs?**
It reads paths incrementally, so memory use stays low.

**CI friendly?**
Yes; exit status plus optional JSON.

**Does it touch the original file paths?**
Never. Fixes, if requested, go to a new file.

**Same input, same output?**
Yes, byte for byte.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Case-insensitive file systems make Readme.md and README.md collide. Reserved names like CON and NUL cannot be files on Windows. Symlinks can make two different paths point to one file. Unicode file names may be stored in NFC or NFD depending on the OS. Windows accepts both slashes but some APIs only one. Path length limits differ between systems and APIs.

## Example run

```
[WARN] cosag path=1 case-insensitive file systems make Readme.md and README.md c
[OK] cosag path=2 reserved names like CON and NUL cannot be files on Windows
[WARN] cosag path=3 symlinks can make two different paths point to one file
[FIXABLE] cosag path=4 Unicode file names may be stored in NFC or NFD depending on 
[FIXABLE] cosag path=5 Windows accepts both slashes but some APIs only one
[WARN] cosag path=6 path length limits differ between systems and APIs
[OK] cosag path=7 case-insensitive file systems make Readme.md and README.md c
[OK] cosag path=8 reserved names like CON and NUL cannot be files on Windows
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Results on stdout, errors on stderr. Stable ordering of results.

## Releases

- No release yet.
