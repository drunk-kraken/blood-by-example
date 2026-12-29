---
title: "Mock a dependency in Blood tests with services"
slug: mock-dependency-tests
target_query: "blood mock service test fake"
source: "Blood Recipes / Cookbook, R46"
brand: "The Drunk Kraken"
unofficial: true
---

# Mock a dependency in Blood tests with services

Declare a service for the dependency and provide a fake layer in tests. Production code can use the default layer.

~~~blood
pub service Prices default Prices.Live {
    fn cents(sku: str) -> u64 fails { std.NotFound }
}

pub layer Prices.Live: Prices {
    fn cents(sku: str) -> u64 fails { std.NotFound } { 100 }
}

pub layer Prices.Fake: Prices {
    fn cents(sku: str) -> u64 fails { std.NotFound } {
        if sku == "rum" { 250 } else { fail std.NotFound {} }
    }
}

pub fn total(skus: Vec<str>) -> u64 needs { Prices } fails { std.NotFound } {
    let sum: u64 = 0
    for s in skus { sum += Prices.cents(s)? }
    sum
}
~~~

## Checked by

~~~blood
test "fake prices" {
    provide { Prices.Fake } {
        assert total(["rum", "rum"])? == 500
        assert (try total(["gold"])).is_err()
    }
}
~~~

## Result

With Prices.Fake, total(["rum", "rum"]) returns 500, and an unknown sku fails with NotFound.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
