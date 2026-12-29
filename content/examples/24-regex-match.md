---
title: "Use regular expressions in Blood"
slug: regex-match
target_query: "blood regex find all matches"
source: "Blood Recipes / Cookbook, R42"
brand: "The Drunk Kraken"
unofficial: true
---

# Use regular expressions in Blood

The regex package compiles a Matcher. captures_all returns every match, and text(hay, 0) gives the matched text.

~~~blood
pub fn find_all(pattern: str, text: str) -> Vec<str> fails { regex.Refused } {
    let m = regex.Matcher.compile(pattern, regex.CompileOptions {})?
    let out: Vec<str> = []
    for c in m.captures_all(text) { out.push(c.text(text, 0) ?? "") }
    out
}
~~~

## Checked by

~~~blood
test "regex find all" {
    assert find_all("[0-9]+", "a12b3")? == ["12", "3"]
}
~~~

## Result

find_all("[0-9]+", "a12b3") returns ["12", "3"].

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
