---
title: "Check if a string is a palindrome in Blood"
slug: check-palindrome
target_query: "blood palindrome"
source: "Blood Recipes / Cookbook, R05"
brand: "The Drunk Kraken"
unofficial: true
---

# Check if a string is a palindrome in Blood

Ignore case and punctuation, keep letters and digits, then compare the list with its reverse.

~~~blood
pub fn is_palindrome(s: str) -> bool {
    let kept: Vec<str> = []
    for c: u32 in s.lower().chars() {
        let one = std.text.from_scalar(c)
        if one.lower() != one.upper() || (c >= '0' && c <= '9') { kept.push(one) }
    }
    let back = kept.clone()
    back.reverse()
    kept == back
}
~~~

## Checked by

~~~blood
test "palindrome" {
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert !is_palindrome("kraken")
}
~~~

## Result

"A man, a plan, a canal: Panama" is a palindrome; "kraken" is not.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
