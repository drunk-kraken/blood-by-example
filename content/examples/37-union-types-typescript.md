---
title: "Discriminated unions as enums in Blood"
slug: union-types-typescript
target_query: "blood enum match typescript union"
source: "Blood for TypeScript Developers, T4"
brand: "The Drunk Kraken"
unofficial: true
---

# Discriminated unions as enums in Blood

A TypeScript discriminated union becomes a Blood enum with data. match must cover every variant.

~~~blood
@derive(Copy, Eq, Show)
pub enum Status { Idle, Loading, Done { items: u64 }, Failed { code: u64 } }

pub fn label(s: Status) -> str {
    match s {
        .Idle => "idle",
        .Loading => "loading",
        .Done { items } => "done: $items",
        .Failed { code } => "failed: $code",
    }
}
~~~

## Result

label(.Done { items: 3 }) returns "done: 3"; label(.Failed { code: 500 }) returns "failed: 500".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
