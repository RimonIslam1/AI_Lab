"""Generate a DOCX file from the Markdown test-case file for `random_move_sim.py`.

Usage:
    pip install python-docx markdown
    python generate_test_docx.py random_move_sim_testcases.md random_move_sim_testcases.docx

This script creates a DOCX file with a table containing the test cases.
"""
import sys
from docx import Document
import markdown
import csv
import io


def md_table_to_rows(md_content):
    # Very simple parser: find the first pipe table and parse rows
    lines = md_content.splitlines()
    table_lines = []
    in_table = False
    for ln in lines:
        if '|' in ln:
            table_lines.append(ln.strip())
            in_table = True
        elif in_table:
            break
    if not table_lines:
        return []
    # remove leading and trailing separator lines if present
    rows = []
    for ln in table_lines:
        # skip the separator line like |---|---|
        if set(ln.replace(' ', '')) <= set('|-:'):
            continue
        # split by | but ignore first and last empty fields due to leading/trailing |
        parts = [p.strip() for p in ln.split('|')]
        # remove possible empty leading/trailing
        if parts and parts[0] == '':
            parts = parts[1:]
        if parts and parts[-1] == '':
            parts = parts[:-1]
        rows.append(parts)
    return rows


def make_docx(md_path, docx_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        md = f.read()
    rows = md_table_to_rows(md)
    if not rows:
        print('No table found in markdown.')
        return
    doc = Document()
    doc.add_heading('Test Cases for random_move_sim.py', level=1)
    table = doc.add_table(rows=1, cols=len(rows[0]))
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(rows[0]):
        hdr_cells[i].text = h
    for r in rows[1:]:
        row_cells = table.add_row().cells
        for i, c in enumerate(r):
            row_cells[i].text = c
    doc.save(docx_path)
    print(f'Wrote {docx_path}')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python generate_test_docx.py input.md output.docx')
    else:
        make_docx(sys.argv[1], sys.argv[2])
