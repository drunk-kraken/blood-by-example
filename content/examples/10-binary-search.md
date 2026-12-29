---
title: "Binary search in Blood"
slug: binary-search
target_query: "blood binary search"
source: "Blood Recipes / Cookbook, R15"
brand: "The Drunk Kraken"
unofficial: true
---

# Binary search in Blood

Search a sorted Vec<i64> and return the index as Option<u64>. Computing the middle as lo + (hi - lo) / 2 avoids overflow.

~~~blood
pub fn binary_search(xs: Vec<i64>, target: i64) -> Option<u64> {
    let lo: u64 = 0
    let hi = xs.len()
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        let v = xs[mid]
        if v == target { return .Some(mid) }
        if v < target { lo = mid + 1 } else { hi = mid }
    }
    .None
}
~~~

## Checked by

~~~blood
test "binary search" {
    let xs: Vec<i64> = [1, 3, 5, 7, 9]
    assert binary_search(xs, 7) == .Some(3)
    assert binary_search(xs, 4) is .None
}
~~~

## Result

binary_search([1, 3, 5, 7, 9], 7) returns .Some(3); searching for 4 returns .None.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
