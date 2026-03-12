# Answer Key — Data Quality Issues in transactions.csv

**This file is for the interviewer. Do not share with candidates.**

## CSV Issues (13 total)

| # | Issue | Location | What to look for |
|---|-------|----------|-----------------|
| 1 | **Mixed date format (MM/DD/YYYY)** | Rows 13, 68, 135 | Three dates use `01/10/2024` format instead of `2024-01-10` |
| 2 | **Mixed date format (DD-Mon-YYYY)** | Row 46 | One date uses `15-Feb-2024` format |
| 3 | **Missing amounts** | Rows 24, 157 | Amount field is empty |
| 4 | **Dollar sign in amount** | Rows 35, 90, 179 | Amount is `$24.99` instead of `24.99` |
| 5 | **Duplicate rows** | After rows 51 and 122 | Two exact duplicate transactions inserted |
| 6 | **Extra whitespace in descriptions** | Rows 31, 89, 146 | Leading/trailing spaces in description field |
| 7 | **Non-numeric amount** | Row 73 | Amount is the string `pending` |
| 8 | **Negative refund amount** | Row 100 | `-45.00` for a refund, while other refunds use positive amounts |
| 9 | **Future date** | Row 186 | Date is `2025-03-15`, well outside the Jan-Jun 2024 data range |
| 10 | **Commas in descriptions** | Rows 61, 141 | Descriptions contain commas (properly CSV-quoted, but may break naive parsers) |
| 11 | **Extra decimal places** | Row 111 | Amount is `29.999` instead of `29.99` or `30.00` |
| 12 | **Duplicate transaction ID** | Row 171 | Same `TXN-` ID as row 56 |
| 13 | **Empty row** | After row 100 | Blank line in the middle of the file |

## How Good Candidates Handle These

**Minimum bar (Tier 1):** Notice during development that some data doesn't parse cleanly. Handle the obvious ones (missing amounts, non-numeric values). Don't crash on the empty row.

**Good (Tier 2):** Normalize all date formats on import. Strip whitespace and currency symbols. Report issues to the user during upload. Handle duplicates.

**Great (Tier 3+):** Build a validation pipeline that catches and reports every issue. Let the user decide what to do with problematic rows (skip, fix, flag). Detect the future date as an anomaly. Handle the inconsistent refund sign convention.

## Evaluation Notes

- Candidates who never mention data issues either didn't look at the data or used an AI that glossed over it
- The duplicate transaction ID is the subtlest issue — most will miss it, and that's fine
- The negative refund is a business logic inconsistency, not a parse error — it tests whether they think about data semantics, not just syntax
- Ask: "Walk me through what happens when you upload this CSV" — their answer reveals how deeply they engaged with the data
