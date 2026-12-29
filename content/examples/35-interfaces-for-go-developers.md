---
title: "Blood interfaces for Go developers: services and layers"
slug: interfaces-for-go-developers
target_query: "blood services layers dependency injection"
source: "Blood for Go Developers, G8"
brand: "The Drunk Kraken"
unofficial: true
---

# Blood interfaces for Go developers: services and layers

Go interfaces used for dependency injection map to Blood services and layers. The function declares needs { Clock2 }, and the caller picks the layer with provide.

~~~blood
pub service Clock2 {
    fn hour() -> u64
}
pub layer Clock2.Fixed: Clock2 { fn hour() -> u64 { 9 } }
pub fn greeting() -> str needs { Clock2 } { if Clock2.hour() < 12 { "morning" } else { "afternoon" } }
~~~

## Result

With Clock2.Fixed, greeting() returns "morning".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
