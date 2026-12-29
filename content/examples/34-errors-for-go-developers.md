---
title: "Blood error handling for Go developers"
slug: errors-for-go-developers
target_query: "blood vs go error handling"
source: "Blood for Go Developers, G3"
brand: "The Drunk Kraken"
unofficial: true
---

# Blood error handling for Go developers

Go returns (T, error) and checks err != nil. Blood functions declare fails { E }, raise with fail, and callers use ?, ?? or try/catch.

~~~blood
@derive(Copy, Eq, Show)
pub enum AgeError { Negative, TooOld }

pub fn check_age(age: i64) -> u64 fails { AgeError } {
    if age < 0 { fail .Negative }
    if age > 150 { fail .TooOld }
    age.to_u64()
}

pub fn age_or_zero(age: i64) -> u64 { check_age(age) ?? 0 }
~~~

## Result

check_age(30) returns 30; age_or_zero(-1) returns 0; check_age(200) fails with TooOld.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
