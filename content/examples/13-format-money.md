---
title: "Format cents as money in Blood"
slug: format-money
target_query: "blood format currency"
source: "Blood Recipes / Cookbook, R25"
brand: "The Drunk Kraken"
unofficial: true
---

# Format cents as money in Blood

Split cents into dollars and the remainder, pad the remainder, and write a literal dollar sign as $$.

~~~blood
pub fn money(cents: i64) -> str {
    let sign = if cents < 0 { "-" } else { "" }
    let abs = if cents < 0 { -cents } else { cents }
    let dollars = abs / 100
    let rest = abs % 100
    let pad = if rest < 10 { "0" } else { "" }
    let out = "$sign$"
    out.push_u64(dollars.to_u64())
    out.push(".$pad$rest")
    out
}
~~~

## Checked by

~~~blood
test "money format" {
    assert money(123456) == "$$1234.56"
    assert money(5) == "$$0.05"
    assert money(-250) == "-$$2.50"
}
~~~

## Result

money(123456) returns "$1234.56"; money(-250) returns "-$2.50".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
