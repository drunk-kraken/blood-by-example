---
title: "Count word frequency in Blood with a Map"
slug: word-frequency
target_query: "blood count word frequency map"
source: "Blood Recipes / Cookbook, R10"
brand: "The Drunk Kraken"
unofficial: true
---

# Count word frequency in Blood with a Map

Use Map<str, u64>. lookup returns an Option, and ?? supplies 0 for a new word.

~~~blood
pub fn word_counts(text: str) -> Map<str, u64> {
    let counts: Map<str, u64> = Map.new()
    for raw in text.split_whitespace() {
        let w = raw.lower()
        let seen = counts.lookup(w) ?? 0
        counts.insert(w, seen + 1)
    }
    counts
}
~~~

## Checked by

~~~blood
test "word counts" {
    let c = word_counts("Rum rum RUM sail")
    assert c.lookup("rum") == .Some(3)
    assert c.lookup("sail") == .Some(1)
}
~~~

## Result

word_counts("Rum rum RUM sail") counts rum 3 times and sail once.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
