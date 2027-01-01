# MigrationManifest

[![CI](https://github.com/kaushiksutariya/MigrationManifest/actions/workflows/test.yml/badge.svg)](https://github.com/kaushiksutariya/MigrationManifest/actions/workflows/test.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue)

Audit a directory of versioned SQL migrations before deploying. Reject unsupported versioned filenames and duplicate normalized versions; calculate SHA-256 for every file. Compare a committed baseline to detect edits or missing migrations.

## Quick start

Python 3.10+; no third-party runtime dependencies. Clone the repository and run:

```sh
git clone https://github.com/kaushiksutariya/MigrationManifest.git
cd MigrationManifest
python cli.py examples/migrations
```

To create your baseline, save the `files` object (not the entire output JSON) in a JSON file and use `--baseline baseline.json` during subsequent runs.

General usage: `python cli.py migrations --baseline baseline.json`.

## Test

```sh
python -m unittest -v
```

## Limitations

Default versioned SQL naming only; not a full Flyway parser. Baseline JSON must be the files object from the first scan. Repeatable migrations are hashed but not validated by filename.

This is an early-stage utility; validate it against your own non-production examples before relying on it in a pipeline. Except for LogScrubKit, a successful check exits 0, detected problems or differences exit 1, and invalid input exits 2 where handled. LogScrubKit is a text filter.

## Contribute

Fork this repository, reproduce an issue with synthetic data, add a test, and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). Feedback on real-world edge cases is welcome.

## License

[MIT](LICENSE)
