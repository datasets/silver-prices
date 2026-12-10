Monthly silver prices from the World Bank's Pink Sheet, from January 1960 to November 2026. Prices are monthly averages in nominal US dollars per troy ounce.

## What stands out

Silver's monthly average fell from about $92 per troy ounce in January 2026 to about $47 in November, a drop of roughly 49%. January was the highest monthly average in this series. These are nominal prices, so the historical ranking does not adjust for inflation; monthly averages also hide daily peaks and troughs.

## Data

[Download the monthly CSV](https://datahub.io/core/silver-prices/_r/-/data/monthly.csv).

| Column | Meaning |
| --- | --- |
| `date` | Observation month, represented by its first day; not a daily price |
| `price_usd_per_troy_ounce` | Monthly average silver price in nominal US dollars per troy ounce |

The 803 rows retain the values in the source workbook without interpolation or inflation adjustment. There are no missing months. A troy ounce is the precious-metals weight unit, not an ordinary ounce.

The World Bank describes the series as UK silver, 99.9% refined, London afternoon fixing. Before July 1976 it uses Handy & Harman; before 1962 the grade is unrefined silver. Those changes in the underlying benchmark mean the full history is not a single unchanged instrument. The series is a price benchmark, not an investment total-return series or a retail purchase price.

## Source and licence

Source: [World Bank Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), [monthly historical workbook](https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx), updated 2 December 2026 and retrieved 10 December 2026. Values come from the `Monthly Prices` sheet's `Silver` column; the series definition comes from its `Description` sheet. The World Bank compiles the series from market providers listed in that workbook.

Reuse follows the World Bank's default [CC BY 4.0 data licence and additional terms](https://datacatalog.worldbank.org/public-licenses). Attribute the World Bank and this extraction; do not imply endorsement. The workbook does not display a separate silver-specific licence. Source terms and the benchmark-provider attribution are recorded in the repository's `archive/PROVENANCE.md`.

## Upkeep and reproduction

This is a **frozen snapshot** retrieved on 10 December 2026. It is not automatically refreshed and should not be read as a current market quote.

The [source repository](https://github.com/datasets/silver-prices) contains the archived workbook, its SHA-256 checksum and an offline build. With Python 3 installed:

```sh
python3 -m pip install -r requirements.txt
python3 build.py
node scripts/validate-datapackage.mjs .
```

The build checks the source checksum, column, unit, complete monthly sequence and selected source values before writing the CSV. Any future automated refresh must run the DataPressr data gate before committing data.
