---
title: "Run tasks in parallel in Blood"
slug: parallel-tasks
target_query: "blood parallel concurrency all par_map"
source: "Blood Recipes / Cookbook, R48"
brand: "The Drunk Kraken"
unofficial: true
---

# Run tasks in parallel in Blood

all { ... } runs branches concurrently and returns a tuple. Task code declares needs { std.tasks.Tasks }.

~~~blood
pub fn parallel_sum(a: Vec<u64>, b: Vec<u64>) -> u64 needs { std.tasks.Tasks } {
    let (x, y) = all {
        a.fold(0) { acc, v => acc + v },
        b.fold(0) { acc, v => acc + v },
    }
    x + y
}
~~~

## Checked by

~~~blood
test "parallel work" {
    provide { std.tasks.Tasks.Deterministic } {
        assert parallel_sum([1, 2], [3, 4]) == 10
        assert parallel_squares([2, 3]) == [4, 9]
    }
}
~~~

## Result

parallel_sum([1, 2], [3, 4]) returns 10.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
