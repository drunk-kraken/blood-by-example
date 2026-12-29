---
title: "Truncate a string with an ellipsis in Blood"
slug: truncate-string
target_query: "blood truncate string ellipsis"
source: "Blood Recipes / Cookbook, R03"
brand: "The Drunk Kraken"
unofficial: true
---

# Truncate a string with an ellipsis in Blood

Truncate by character budget, not bytes, and keep the ellipsis inside the budget.

~~~blood
pub fn truncate(s: str, max_chars: u64) -> str {
    if s.char_count() <= max_chars { return s.clone() }
    if max_chars <= 1 { return "…" }
    let out = ""
    let n: u64 = 0
    for c: u32 in s.chars() {
        if n + 1 >= max_chars { break }
        std.text.push_scalar(mut out, c)
        n += 1
    }
    out.push("…")
    out
}
~~~

## Checked by

~~~blood
test "truncate adds ellipsis" {
    assert truncate("hello world", 8) == "hello w…"
    assert truncate("short", 8) == "short"
}
~~~

## Result

truncate("hello world", 8) returns "hello w…"; truncate("short", 8) returns "short".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
