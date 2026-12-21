---
name: ai-image-video-models-directory
description: Curated, machine-readable directory and pure-stdlib CLI for discovering, filtering, and exporting open-weight generative media models across text-to-image, video generation, editing/control, and image-to-3D.
---

# ai-image-video-models-directory

Query, filter, export, and regenerate a curated catalog of downloadable open-weight text-to-image, video generation, spatial editing/control, and image-to-3D models using a zero-dependency Python 3.10+ CLI (`model-dir`).

## Guardrails

- Keep runtime code strictly pure-stdlib with zero third-party dependencies, zero model weights, and zero vendored upstream code.
- Record verified model-card or repository links (`repo`), exact license identifiers, and best-effort `commercial_ok` flags in `data.py`.
- Regenerate `README.md` via `python3 main.py generate` whenever `data.py` or `report.py` changes so `README.md` matches `report.generate()`.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when referencing connected epistemic memory and policy analysis ecosystems.

## CLI Workflow

1. List all open-weight media models or filter by category/commercial license flag:
   `python3 main.py list` or `python3 main.py list --category video_model --commercial`
2. Search across names, organizations, licenses, notes, and tags:
   `python3 main.py search flux`
3. Export machine-readable JSON or CSV snapshots:
   `python3 main.py export --format json > media-models.json`
4. Regenerate `README.md` and run unit tests:
   `python3 main.py generate && python3 -m pytest -q`
