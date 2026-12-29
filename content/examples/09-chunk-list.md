---
title: "Split a list into chunks in Blood"
slug: chunk-list
target_query: "blood chunk list batches"
source: "Blood Recipes / Cookbook, R14"
brand: "The Drunk Kraken"
unofficial: true
---

# Split a list into chunks in Blood

Collect items into a batch and move it out with std.mem.take when it reaches the requested size.

~~~blood
pub fn chunks(xs: Vec<i64>, size: u64) -> Vec<Vec<i64>> {
    let out: Vec<Vec<i64>> = []
    if size == 0 { return out }
    let current: Vec<i64> = []
    for x in xs {
        current.push(x)
        if current.len() == size { out.push(std.mem.take(mut current)) }
    }
    if !current.is_empty() { out.push(current) }
    out
}
~~~

## Checked by

~~~blood
test "chunks split evenly" {
    assert chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunks([1], 0).is_empty()
}
~~~

## Result

chunks([1, 2, 3, 4, 5], 2) returns [[1, 2], [3, 4], [5]].

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
