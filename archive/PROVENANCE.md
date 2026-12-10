# Silver monthly source provenance

Retrieved 2026-12-10 after reading the source landing page and its linked licensing page. Request user agent: `datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

Source: World Bank, Commodity Price Data (The Pink Sheet), monthly nominal US-dollar prices. Landing page: https://www.worldbank.org/en/research/commodity-markets . The December 2026 Monthly prices link points to https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx . Archived unchanged as `archive/CMO-Historical-Data-Monthly.xlsx` (588,632 bytes). Workbook says Updated on December 02, 2026.

SHA-256: `d7a0549513bec7dc4e3d86973f9ff723082cfd045b2c4a3283b6a4088ecc4e14`.

## Exact selection and meaning

Sheet `Monthly Prices`: `BT5` = `Silver`, `BT6` = `($/troy oz)`, dates in column A; observations `A7:A809` and `BT7:BT809`. There are 803 consecutive months from `1960M01` to `2026M11`, all silver values numeric and none missing. First value 0.9, last value 47.4. These are nominal USD per troy ounce, monthly prices; not daily observations or a real-price series.

Workbook `Description!B105` defines: “Silver (UK), 99.9% refined, London afternoon fixing; prior to July 1976 Handy & Harman. Grade prior to 1962 unrefined silver.” Definition changes make the full history a linked benchmark series rather than one unchanged market specification.

`Description!T105` lists upstream sources: American Metal Market; Australian Mineral Economics Pty. Ltd.; Bloomberg Finance L.P.; London Bullion Market; Metals Week; Metals Statistics; Platts Metasl Week [source spelling]; The Silver Institute, Silver World Supply & Demand; Thomson Reuters Datastream; World Bank.

## Licence and limitations

Primary licensing citation: World Bank Data Access and Licensing, https://datacatalog.worldbank.org/public-licenses (linked under Using this Data on the commodity-markets page). It identifies CC BY 4.0 with mandatory additional mediation/arbitration terms as the default for World Bank-produced open datasets; other licences must be labelled. Licence deed: https://creativecommons.org/licenses/by/4.0/ . Attribute World Bank and this source, link the licence, and identify transformations. No alternative licence was found in the workbook. Preserve the World Bank additional terms and upstream-source acknowledgement; do not imply World Bank endorsement.

Important qualification: the commodity page’s separate Terms of use for Datasets link, https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets , currently redirects to https://www.worldbank.org/ext/en/legal/terms-conditions . General website terms distinguish datasets with specific terms from other website materials, whose commercial/derivative use is restricted. The CC-BY basis here is the source page’s directly linked Data Access and Licensing policy, not the general website-materials permission, nor a silver-specific licence printed in the workbook. The workbook contains third-party source acknowledgements. This archive records the actual observed terms and does not claim independent clearance from each upstream vendor.

Short licensing evidence and source URLs are saved in `archive/licence-excerpts.md`; no full website HTML retained.

## Independent presentation check

Archived December 2, 2026 Pink Sheet PDF from https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Pink-Sheet-December-2026.pdf as `archive/CMO-Pink-Sheet-December-2026.pdf`; SHA-256 `d2ba2c7a799b3bf8f4fb42b299e9717cc4cfe1d174dc96bdd927800b7d32d89d`. Page 2 Silver row confirms September 2026 = 64.6, October = 57.0 and November = 47.4 USD per troy ounce, all matching the workbook. Page 3 confirms the present Silver (UK), 99.9% refined, London afternoon fixing definition. The workbook Mismatch Details sheet contains no Silver entry.
