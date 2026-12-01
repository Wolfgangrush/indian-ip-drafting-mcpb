"""Tests for skills/_ip_drafting_base/fix_docx_tables.py."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

SRC_ROOT = Path(__file__).resolve().parent.parent
FIX_SCRIPT = SRC_ROOT / "skills" / "_ip_drafting_base" / "fix_docx_tables.py"


def _load_fix_module():
    spec = importlib.util.spec_from_file_location("fix_docx_tables", FIX_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_fix_docx_file_applies_profiles_and_header_formatting(tmp_path: Path) -> None:
    mod = _load_fix_module()
    docx_path = tmp_path / "sample.docx"

    doc = Document()
    for cols in (5, 4, 3, 2):
        tbl = doc.add_table(rows=2, cols=cols)
        for c in range(cols):
            tbl.cell(0, c).text = f"H{c}"
            tbl.cell(1, c).text = f"V{c}"
    doc.save(str(docx_path))

    fixed_count = mod.fix_docx_file(docx_path)
    assert fixed_count == 4

    out = Document(str(docx_path))
    expected_profiles = [
        mod.PROFILES[5],
        mod.PROFILES[4],
        mod.PROFILES[3],
        mod.PROFILES[2],
    ]
    for table, expected_pcts in zip(out.tables, expected_profiles):
        layouts = table._tbl.tblPr.findall(qn("w:tblLayout"))
        assert len(layouts) == 1
        assert layouts[0].get(qn("w:type")) == "fixed"

        grid_cols = table._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
        assert len(grid_cols) == len(expected_pcts)
        for grid_col, pct in zip(grid_cols, expected_pcts):
            expected_twips = int((mod.USABLE_WIDTH_CM * pct / 100) * 567)
            assert int(grid_col.get(qn("w:w"))) == expected_twips

        for cell in table.rows[0].cells:
            for p in cell.paragraphs:
                assert p.alignment == WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    assert run.bold is True
