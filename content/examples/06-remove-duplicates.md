---
title: "Remove duplicates from a list in Blood"
slug: remove-duplicates
target_query: "blood unique list remove duplicates"
source: "Blood Recipes / Cookbook, R11"
brand: "The Drunk Kraken"
unofficial: true
---

# Remove duplicates from a list in Blood

Set.insert returns true only for new values, which keeps the first occurrence of each item in order.

~~~blood
pub fn unique(xs: Vec<str>) -> Vec<str> {
    let seen: Set<str> = Set.new()
    let out: Vec<str> = []
    for x in xs {
        if seen.insert(x.clone()) { out.push(x.clone()) }
    }
    out
}
~~~

## Checked by

~~~blood
test "unique keeps order" {
    assert unique(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
}
~~~

## Result

unique(["b", "a", "b", "c", "a"]) returns ["b", "a", "c"].

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
