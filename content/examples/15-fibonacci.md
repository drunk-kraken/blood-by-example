---
title: "Fibonacci with a loop in Blood"
slug: fibonacci
target_query: "blood fibonacci loop"
source: "Blood Recipes / Cookbook, R27"
brand: "The Drunk Kraken"
unofficial: true
---

# Fibonacci with a loop in Blood

A stateful loop carries the counter and the last two values, and ends with continue(...) or break value.

~~~blood
pub fn fib(n: u64) -> u64 {
    loop (i: u64 = 0, a: u64 = 0, b: u64 = 1) {
        if i >= n { break a }
        continue(i + 1, b, a + b)
    }
}
~~~

## Checked by

~~~blood
test "fibonacci" {
    assert fib(10) == 55
}
~~~

## Result

fib(10) returns 55.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
