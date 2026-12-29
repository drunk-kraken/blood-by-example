---
title: "Define and handle custom errors in Blood"
slug: custom-errors
target_query: "blood error handling fails catch"
source: "Blood Recipes / Cookbook, R45"
brand: "The Drunk Kraken"
unofficial: true
---

# Define and handle custom errors in Blood

Errors are ordinary enums. A function declares fails { ParseProblem }, raises with fail, and callers recover with try/catch.

~~~blood
@derive(Copy, Eq, Show)
pub enum ParseProblem { Empty, NotANumber, TooBig }

pub fn parse_port(text: str) -> u64 fails { ParseProblem } {
    let t = text.trim()
    if t.is_empty() { fail .Empty }
    let n = std.num.parse_u64(t) ?? fail .NotANumber
    if n > 65535 { fail .TooBig }
    n
}

pub fn port_or_default(text: str) -> u64 {
    try {
        parse_port(text)?
    } catch {
        ParseProblem.Empty => 8080,
        ParseProblem.NotANumber => 8080,
        ParseProblem.TooBig => 65535,
    }
}
~~~

## Checked by

~~~blood
test "port parsing and recovery" {
    assert parse_port(" 443 ")? == 443
    assert port_or_default("") == 8080
    assert port_or_default("99999") == 65535
    let bad: Option<u64> = try parse_port("abc")
    assert bad.is_none()
}
~~~

## Result

parse_port(" 443 ") returns 443; port_or_default("") returns 8080; port_or_default("99999") returns 65535.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
