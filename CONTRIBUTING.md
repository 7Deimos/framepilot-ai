# Contributing

Thanks for your interest in FramePilot AI.

The project is in an early stage. The first contribution target is the local media inventory CLI. Roadmap ideas are not implemented features unless documented as such in the README.

## Development

```bash
python -m venv .venv
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Pull requests

- Keep changes focused and explain the problem they solve.
- Add or update tests for behavior changes.
- Avoid runtime dependencies without a clear reason.
- Never commit private footage, client files, credentials, or API keys.
- Document platform-specific limitations.

For larger changes, open an issue first to discuss the approach.
