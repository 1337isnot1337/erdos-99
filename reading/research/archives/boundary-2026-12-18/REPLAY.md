> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/REPLAY.md) · source SHA-256 `4f4cacb4c766ee46105c2a91a1be1f79956b3b230bac432e2347a42d94bf5e6e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Source identity and checks

[Boundary notes](README.md) · [Index](INDEX.md)

## Historical inputs

The original directory had no Git history. The [inventory](../../../../research/archives/boundary-2026-12-18/SOURCE.tsv) identifies the 149 research files retained from 18 December 2026. They comprise 76 notes, 70 Python programs, one C++ program and two coefficient files. An administrative session log is outside this inventory. No third-party downloads or build products are included.

The public copies use relative links, GitHub math delimiters and a review notice on each note. The reproduction instructions in [BOUND](BOUND.md) use the current directory. The opening docstrings of [check.py](../../../../research/archives/boundary-2026-12-18/check.py), [hinge_check.py](../../../../research/archives/boundary-2026-12-18/hinge_check.py) and [stop_check.py](../../../../research/archives/boundary-2026-12-18/stop_check.py) have editorial changes. Their syntax trees after the docstring are identical to the original programs. Twelve scripts lost a blank line at the end of the file. In total 14 Python files changed, with no change to the executable syntax trees. The C++ source, both coefficient files and the remaining Python programs are byte-identical. All files have regular, non-executable Git mode `100644`.

For either version, sort rows by path using byte order. For each file append the Git mode, one space, the lowercase SHA-256 of its raw bytes, two spaces, the path and one line feed. Hash the concatenated UTF-8 bytes with SHA-256.

| Version | Bytes | Inventory digest |
| --- | ---: | --- |
| Original inputs | 1,182,923 | `1cf1b4ca324f79cfc879b411c77adead890355150d3db3c7d64f795310be5bd2` |
| Published inputs | 1,213,676 | `ab398d7907c7eed0b0c225c7cd2ae3c436781d5a7eeb0d3190a289ddfdcd0da3` |

The new files are [README.md](README.md), [INDEX.md](INDEX.md), this record, [SOURCE.tsv](../../../../research/archives/boundary-2026-12-18/SOURCE.tsv), [RESONANCE.md](RESONANCE.md) and [resonance_check.py](../../../../research/archives/boundary-2026-12-18/resonance_check.py). Together with the 149 listed inputs these account for all 155 files. The Git tree in the intake record covers the new files as well.

To check the published input set without running a research script, use this command here.

```sh
python3 -I -B - <<'PY'
import csv
from hashlib import sha256
from pathlib import Path
with open('SOURCE.tsv', encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
assert len(rows) == len({r['path'] for r in rows}) == 149
digest = sha256()
for row in sorted(rows, key=lambda r: r['path']):
    p = Path(row['path'])
    assert p.parent == Path('.') and not p.is_symlink() and p.is_file()
    data = p.read_bytes()
    h = sha256(data).hexdigest()
    assert len(data) == int(row['bytes']) and h == row['sha256']
    assert row['mode'] == '100644' and not (p.stat().st_mode & 0o111)
    digest.update(f"100644 {h}  {p.name}\n".encode())
assert digest.hexdigest() == 'ab398d7907c7eed0b0c225c7cd2ae3c436781d5a7eeb0d3190a289ddfdcd0da3'
print('149 files matched')
PY
```

## Checks on 22 December

All 70 historical Python programs exited successfully under CPython 3.14.10. I ran each file with assertions enabled and no arguments, using `python3 -I -B` in its own directory. I repeated the 14 tests whose source bytes changed on publication. Their outputs matched the original runs byte for byte. The 56 unchanged programs used the same inputs. The new character test also passed. Floating-point output and the order of diagnostics may vary by platform.

The manifest here covers source identity. The repository also generates a separate [reading edition](../../../README.md) with source links and a display manifest. Neither manifest establishes a proof.

[BOUND](BOUND.md) records the original tests. The new builds used GCC 16.2.1 with the options in the note and Clang 23.1.7 with the following options.

```sh
clang++ -std=c++20 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined verify_bound.cpp -o verify_bound_clang
./verify_bound_clang
```

Both builds reported the same cumulative counts. Each count includes earlier work in that run.

| Tetrahedra | Leaves | Maximum depth |
| ---: | ---: | ---: |
| 25,835 | 12,918 | 32 |
| 68,278 | 34,140 | 32 |
| 103,741 | 51,872 | 32 |

For a negative control, a separate source copy used `factor=rational(900,1000)` instead of `factor=rational(1011,1000)`. The GCC build of that copy exited with status 1 and reported a nonpositive margin of about −0.0230173 at the triple (1, 2, 4). The published program retains the original coefficient.

[RESONANCE](RESONANCE.md) adds a test in rational and quadratic arithmetic. For 491 distinct reduced values of the horizontal component with denominator at most 40 in the middle sector, ten had an integer period. On the others, 204,425 individual character tests agreed with the proposed generator.

The scope of these checks is the arithmetic performed by the programs. The external reductions, implications for every global minimizer, analytic estimates, limit passages and geometric interpretation of the code remain unreviewed. No canonical certificate is added.
