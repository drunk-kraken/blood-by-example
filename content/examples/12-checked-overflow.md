---
title: "Handle integer overflow in Blood"
slug: checked-overflow
target_query: "blood integer overflow checked add"
source: "Blood Recipes / Cookbook, R22"
brand: "The Drunk Kraken"
unofficial: true
---

# Handle integer overflow in Blood

Addition traps on overflow in every build mode. checked_add fails with std.Overflow instead, so the caller can recover.

~~~blood
pub fn checked_sum(xs: Vec<u64>) -> u64 fails { std.Overflow } {
    let acc: u64 = 0
    for x in xs { acc = acc.checked_add(x)? }
    acc
}
~~~

## Checked by

~~~blood
test "checked sum" {
    assert checked_sum([1, 2, 3])? == 6
    assert (try checked_sum([std.u64.MAX, 1])).is_err()
}
~~~

## Result

checked_sum([1, 2, 3]) returns 6; checked_sum([u64.MAX, 1]) fails with Overflow.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
