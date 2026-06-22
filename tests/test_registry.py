"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.MODELS) >= 20


def test_unique_names():
    names = [m.name for m in data.MODELS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_repo_and_fields():
    for m in data.MODELS:
        assert m.repo, f"{m.name} has no repo"
        assert isinstance(m.category, data.Category)
        assert m.org.strip() and m.license.strip() and m.note.strip()


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🎨 Open Image & Video Models Directory" in md
    for label in {m.category.label for m in data.MODELS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(m) for m in data.MODELS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.MODELS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--commercial"])
    assert ns.func is cli.cmd_list and ns.commercial
    ns = parser.parse_args(["search", "flux"])
    assert ns.func is cli.cmd_search
