# Contributing

This is a curated directory of public **open-weight media models**. Listings are
pointers to upstream model cards/repos (name, org, license, links) — no weights
or third-party code are vendored. (This is the *models* catalog; hosted image
APIs live in a separate directory.)

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Model(...)` with accurate org, category,
   the exact license, a best-effort `commercial_ok` flag, a note, and a repo /
   model-card link. Cite a source; omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the model card.

## Quality bar

- Record the EXACT license (many are non-commercial/community). Every entry must
  link a repo/model card.
- `python main.py generate` must leave `README.md` unchanged in CI.
