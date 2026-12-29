---
title: "How to reverse a string in Blood"
slug: reverse-a-string
target_query: "reverse string blood language"
source: "Blood Recipes / Cookbook, R01"
brand: "The Drunk Kraken"
unofficial: true
---

# How to reverse a string in Blood

Reversing a string in Blood by bytes would break multi-byte characters such as accents. Iterate Unicode scalars with chars(), collect them, reverse the list and join it back.

~~~blood
pub fn reverse(s: str) -> str {
    let chars: Vec<str> = []
    for c: u32 in s.chars() { chars.push(std.text.from_scalar(c)) }
    chars.reverse()
    std.text.join(chars, "")
}
~~~

## Checked by

~~~blood
test "reverse keeps accents" {
    assert reverse("héllo") == "olléh"
    assert reverse("") == ""
}
~~~

## Result

reverse("héllo") returns "olléh".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
