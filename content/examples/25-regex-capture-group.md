---
title: "Extract a regex capture group in Blood"
slug: regex-capture-group
target_query: "blood regex capture group email domain"
source: "Blood Recipes / Cookbook, R43"
brand: "The Drunk Kraken"
unofficial: true
---

# Extract a regex capture group in Blood

captures returns the first match, and text(hay, 1) returns capture group 1.

~~~blood
pub fn email_domain(text: str) -> Option<str> fails { regex.Refused } {
    let m = regex.Matcher.compile("[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+)", regex.CompileOptions {})?
    if m.captures(text) is .Some(c) { c.text(text, 1) } else { .None }
}
~~~

## Checked by

~~~blood
test "regex capture group" {
    assert email_domain("write to ada@example.com today")? == .Some("example.com")
    assert email_domain("no mail here")? is .None
}
~~~

## Result

email_domain("write to ada@example.com today") returns .Some("example.com").

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
