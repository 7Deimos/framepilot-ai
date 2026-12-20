# FramePilot AI

**An open-source toolkit for practical video-editing workflows.**

FramePilot AI is an early-stage project built around real workflow problems encountered by video editors and content creators.

## What works today

The first starter release is a local Python CLI that:
- Recursively inventories video, audio, image, and other files.
- Exports inventories as JSON or CSV.
- Optionally calculates SHA-256 hashes to find exact duplicate files.
- Runs locally; it does not upload media.

## Install

Requires Python 3.10+.

```bash
git clone https://github.com/7Deimos/framepilot-ai.git
cd framepilot-ai
python -m venv .venv
```

Activate the environment:

**Windows PowerShell:** `.venv\Scripts\Activate.ps1`

**macOS/Linux:** `source .venv/bin/activate`

Then:

```bash
python -m pip install -e .
framepilot scan ./my-footage
framepilot scan ./my-footage --format json --output inventory.json
framepilot scan ./my-footage --format csv --output inventory.csv
framepilot scan ./my-footage --duplicates
```

Run tests with:

```bash
python -m unittest discover -s tests -v
```

You can also run without installing:

```bash
PYTHONPATH=src python -m framepilot scan ./my-footage
```

## Project status

This is an initial starter, not a finished AI editor. After Effects and Blender integrations, AI-assisted footage analysis, and editing automation are roadmap ideas—not implemented features yet.

See [ROADMAP.md](ROADMAP.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
