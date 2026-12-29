---
title: "Parse CSV in Blood"
slug: parse-csv
target_query: "blood parse csv"
source: "Blood Recipes / Cookbook, R39"
brand: "The Drunk Kraken"
unofficial: true
---

# Parse CSV in Blood

The csv package reads records, including quoted fields with commas. It is a dependency, declared in package.blood.

~~~blood
pub fn csv_rows(text: str) -> Vec<Vec<str>> fails { csv.Error, std.Malformed } {
    let bytes = std.bytes.of_str(text)
    let opts = csv.Options.rfc4180()
    let cur = csv.Cursor.new(csv.bom_len(bytes), 1)
    let rec = csv.OwnedRecord.new()
    let out: Vec<Vec<str>> = []
    while cur.next_record(bytes, opts, mut rec)? is .Some(row) {
        let fields: Vec<str> = []
        for i in 0..rec.len() { fields.push(std.text.from_utf8_slice(rec.field(i))?) }
        out.push(move fields)
    }
    out
}
~~~

## Checked by

~~~blood
test "csv with quoted comma" {
    let rows = csv_rows("name,city\n\"Lovelace, Ada\",London\n")?
    assert rows.len() == 2
    assert rows[1][0] == "Lovelace, Ada"
}
~~~

## Result

The row "Lovelace, Ada",London parses into the fields "Lovelace, Ada" and "London".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
