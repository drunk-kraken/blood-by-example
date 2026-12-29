---
title: "Write CSV and quote fields in Blood"
slug: write-csv
target_query: "blood write csv escape"
source: "Blood Recipes / Cookbook, R41"
brand: "The Drunk Kraken"
unofficial: true
---

# Write CSV and quote fields in Blood

Quote a field when it contains a comma, a quote or a newline, and double any inner quotes (RFC 4180).

~~~blood
pub fn csv_escape(field: str) -> str {
    if field.contains(",") || field.contains("\"") || field.contains("\n") {
        let doubled = field.replace("\"", "\"\"")
        "\"${doubled}\""
    } else {
        field.clone()
    }
}

pub fn csv_write(rows: Vec<Vec<str>>) -> str {
    let out = ""
    for row in rows {
        let cells: Vec<str> = row.map { f => csv_escape(f) }
        out.push("${std.text.join(cells, ",")}\n")
    }
    out
}
~~~

## Checked by

~~~blood
test "csv writing quotes" {
    let rows: Vec<Vec<str>> = [["name", "note"], ["ada", "likes \"quotes\", and commas"]]
    assert csv_write(rows) == "name,note\nada,\"likes \"\"quotes\"\", and commas\"\n"
}
~~~

## Result

A field containing quotes and a comma is written inside quotes, with inner quotes doubled.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
