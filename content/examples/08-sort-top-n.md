---
title: "Sort a list and take the top N in Blood"
slug: sort-top-n
target_query: "blood sort descending top n"
source: "Blood Recipes / Cookbook, R13"
brand: "The Drunk Kraken"
unofficial: true
---

# Sort a list and take the top N in Blood

sort_by takes a comparator. Swap the arguments to sort descending, then copy the first N items.

~~~blood
@derive(Eq, Show)
pub struct Player { name: str, score: i64 }

pub fn top(players: Vec<Player>, n: u64) -> Vec<Player> {
    let sorted = players.clone()
    sorted.sort_by { a, b => b.score.cmp(a.score) }
    let out: Vec<Player> = []
    for i in 0..sorted.len() {
        if i >= n { break }
        out.push(sorted[i].clone())
    }
    out
}
~~~

## Checked by

~~~blood
test "top players" {
    let p: Vec<Player> = [Player { name: "a", score: 10 }, Player { name: "b", score: 30 }, Player { name: "c", score: 20 }]
    let t = top(p, 2)
    assert t.len() == 2 && t[0].name == "b" && t[1].name == "c"
}
~~~

## Result

top(players, 2) returns the players with scores 30 and 20, in that order.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
