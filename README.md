# Hopper suite contracts

Nine Grasshopper plugins ship independently. This repository records what each plugin can expect from its peers and how to test those expectations. It has no runtime component and installs nothing in Rhino.

| Document | Purpose |
| --- | --- |
| [Contract](CONTRACT.md) | Canvas messages, gesture ownership, document changes and rendering |
| [Save behavior](SAVE.md) | Automatic wire updates, safe persistence and failure cases |
| [Acceptance checks](ACCEPTANCE.md) | Combined scenarios in Rhino |
| [Candidate revisions](candidates.csv) | Exact source revisions to test, with links to each PR |

[Windows test results and remaining checks](RESULTS.md) cover the pinned combination.

## Run checks

Use Python 3.10 or newer. No third-party packages are needed.

```sh
python -m unittest discover -s tests
python check.py
```

The second command checks pinned source files on GitHub. To run offline, pass a directory containing local Git repositories named as in the CSV. The commits must be present. No branch is switched.

```sh
python check.py --local path/to/repos
```

These checks catch drift in message names, shape identity, shared hook source, Format layout IDs and the HopperCode transaction marker. They cannot prove input routing or correct file writes in a live host. The candidate list describes the review baseline. Partial means the combination has run together with some scenarios outstanding.

## Updating a candidate

Change one revision at a time. Run its own tests and the relevant peer checks with the current and oldest supported versions. Record what was exercised and what remains unknown. Run the full [matrix](ACCEPTANCE.md) before expanding the compatibility claim. Keep real customer definitions, machine paths, licensing information and private logs out of this repository.
