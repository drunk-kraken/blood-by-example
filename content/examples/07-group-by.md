---
title: "Group and sum records by key in Blood"
slug: group-by
target_query: "blood group by map"
source: "Blood Recipes / Cookbook, R12"
brand: "The Drunk Kraken"
unofficial: true
---

# Group and sum records by key in Blood

Accumulate totals in a Map keyed by the grouping field. Note that region is a reserved keyword in Blood, so this example uses zone.

~~~blood
@derive(Eq, Show)
pub struct Sale { zone: str, amount: i64 }

pub fn totals_by_zone(sales: Vec<Sale>) -> Map<str, i64> {
    let totals: Map<str, i64> = Map.new()
    for s in sales {
        let prev = totals.lookup(s.zone) ?? 0
        totals.insert(s.zone.clone(), prev + s.amount)
    }
    totals
}
~~~

## Checked by

~~~blood
test "group by zone" {
    let t = totals_by_zone([Sale { zone: "north", amount: 3 }, Sale { zone: "south", amount: 5 }, Sale { zone: "north", amount: 4 }])
    assert t.lookup("north") == .Some(7)
    assert t.lookup("south") == .Some(5)
}
~~~

## Result

north totals 7 and south totals 5 for the sample sales.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
