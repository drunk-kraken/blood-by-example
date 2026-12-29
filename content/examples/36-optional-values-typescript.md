---
title: "Option types in Blood for TypeScript developers"
slug: optional-values-typescript
target_query: "blood option undefined null typescript"
source: "Blood for TypeScript Developers, T3"
brand: "The Drunk Kraken"
unofficial: true
---

# Option types in Blood for TypeScript developers

TypeScript uses undefined, null and optional properties. Blood has no null; absence is Option<T>, checked with is .Some(...) or defaulted with ??.

~~~blood
pub fn display_email(u: User) -> str {
    if u.email.is_empty() { "(no email)" } else { u.email.clone() }
}

pub fn first(xs: Vec<str>) -> Option<str> { xs.get_cloned(0) }
~~~

## Result

first(["a"]) returns .Some("a"); first([]) returns .None.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
