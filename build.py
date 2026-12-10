"""Rebuild the frozen World Bank Pink Sheet silver series, offline.
Source and terms: archive/PROVENANCE.md. Retrieved 2026-12-10.
"""
from pathlib import Path
import csv
import hashlib
import math
import re
import openpyxl

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'archive/CMO-Historical-Data-Monthly.xlsx'
SHA256 = 'd7a0549513bec7dc4e3d86973f9ff723082cfd045b2c4a3283b6a4088ecc4e14'

def build():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise ValueError('Frozen workbook checksum changed; review a new snapshot before rebuilding')
    book = openpyxl.load_workbook(SOURCE, read_only=True, data_only=True)
    sheet = book['Monthly Prices']
    source_rows = list(sheet.values)
    assert source_rows[4][71] == 'Silver', 'Expected Silver in BT5'
    assert source_rows[5][71] == '($/troy oz)', 'Source unit changed'
    rows = []
    for row in source_rows[6:]:
        period, value = row[0], row[71]
        if period is None:
            assert value is None, 'Price without period'
            continue
        assert isinstance(period, str) and re.fullmatch(r'\d{4}M(?:0[1-9]|1[0-2])', period), period
        assert isinstance(value, (int, float)) and math.isfinite(value) and value > 0, (period, value)
        rows.append((period[:4] + '-' + period[5:] + '-01', value))
    assert len(rows) == 803 and rows[0][0] == '1960-01-01' and rows[-1][0] == '2026-11-01'
    months = [int(date[:4])*12 + int(date[5:7]) for date, _ in rows]
    assert all(b-a == 1 for a,b in zip(months, months[1:])), 'Missing/duplicate/out-of-order month'
    # Independently visible source/Pink Sheet anchors prevent a column or row shift.
    values = dict(rows)
    assert values['1980-01-01'] == 38.9 and values['2026-01-01'] == 92.1 and values['2026-11-01'] == 47.4
    (ROOT / 'data').mkdir(exist_ok=True)
    with (ROOT / 'data/monthly.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['date', 'price_usd_per_troy_ounce'])
        writer.writerows(rows)
    book.close()
    print(f'Wrote {len(rows)} months: {rows[0][0]} to {rows[-1][0]}')

if __name__ == '__main__':
    build()
