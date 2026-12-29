---
title: "Encode and decode JSON in Blood"
slug: json-encode-decode
target_query: "blood json parse serialize"
source: "Blood Recipes / Cookbook, R37"
brand: "The Drunk Kraken"
unofficial: true
---

# Encode and decode JSON in Blood

Derive std.Json on a struct to get encoding and decoding. decode checks the JSON against the struct and fails with std.json.Bad.

~~~blood
@derive(std.Json, Eq, Show)
pub struct User { id: u64, name: str, tags: Vec<str> = [] }

pub fn to_json(u: User) -> str { std.json.encode(u) }

pub fn from_json(text: str) -> User fails { std.json.Bad } { std.json.decode<User>(text)? }
~~~

## Checked by

~~~blood
test "json round trip" {
    let u = User { id: 1, name: "Ada", tags: ["crew"] }
    let text = to_json(u)
    assert text == r#"{"id":1,"name":"Ada","tags":["crew"]}"#
    assert from_json(text)? == u
    assert from_json(r#"{"id":2,"name":"Bo"}"#)?.tags.is_empty()
}
~~~

## Result

Encoding the sample user returns {"id":1,"name":"Ada","tags":["crew"]}, and decoding it returns the same value.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
