"""List the other reaction terms on GLP-1 reports that name Sunburn.

Sunburn was a negative control, but it was flagged for GLP-1 drugs. This script
shows which terms are reported with it, to check whether the reports describe
sunburn or altered skin sensation.

Input
    the glp1.sqlite database (tables exposure_report, reac and pt)

Output
    outputs/sunburn_cooccurring_terms.csv   one row per term, most reports first.
                                            The first row is Sunburn itself, so
                                            its count is the number of reports.

Run from the repo root:  python scripts/09_sunburn_terms.py
"""

import argparse

import pandas as pd

from common import CLASS_EXPOSURE, OUTPUTS, connect

QUERY = """
WITH sunburn AS (
    SELECT DISTINCT e.primaryid
    FROM exposure_report e
    JOIN reac x USING (primaryid)
    JOIN pt USING (pt_id)
    WHERE e.exposure = ? AND pt.pt_key = 'SUNBURN'
)
SELECT pt.pt AS term, COUNT(DISTINCT x.primaryid) AS reports
FROM sunburn s
JOIN reac x USING (primaryid)
JOIN pt USING (pt_id)
GROUP BY pt.pt
ORDER BY reports DESC, term
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", help="path to glp1.sqlite (default: from common.py)")
    args = parser.parse_args()

    con = connect(args.db)
    terms = pd.read_sql(QUERY, con, params=(CLASS_EXPOSURE,))
    con.close()

    # Self-check: every report has Sunburn, so it must be the top row.
    assert terms.iloc[0]["term"].upper() == "SUNBURN", terms.head()

    out = OUTPUTS / "sunburn_cooccurring_terms.csv"
    terms.to_csv(out, index=False)
    print(f"{terms.iloc[0]['reports']} Sunburn reports; wrote {len(terms)} terms to {out}")
    print(terms.head(8).to_string(index=False))


if __name__ == "__main__":
    main()
