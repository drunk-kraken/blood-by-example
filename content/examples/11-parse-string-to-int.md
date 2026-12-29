---
title: "Parse a string to an integer in Blood"
slug: parse-string-to-int
target_query: "blood parse string to int"
source: "Blood Recipes / Cookbook, R21"
brand: "The Drunk Kraken"
unofficial: true
---

# Parse a string to an integer in Blood

std.num.parse_i64 fails with std.Malformed or std.Overflow. Propagate with ? to stop at the first bad token.

~~~blood
pub fn parse_ints(text: str) -> Vec<i64> fails { std.Malformed, std.Overflow } {
    let out: Vec<i64> = []
    for tok in text.split_whitespace() { out.push(std.num.parse_i64(tok)?) }
    out
}
~~~

## Checked by

~~~blood
test "parse ints" {
    assert parse_ints("1 -2  30")? == [1, -2, 30]
    let bad: Option<Vec<i64>> = try parse_ints("1 x")
    assert bad.is_none()
}
~~~

## Result

parse_ints("1 -2  30") returns [1, -2, 30]; "1 x" fails.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
