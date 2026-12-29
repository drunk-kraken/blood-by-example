---
title: "Count words, lines and characters in Blood"
slug: count-words-lines
target_query: "blood word count"
source: "Blood Recipes / Cookbook, R02"
brand: "The Drunk Kraken"
unofficial: true
---

# Count words, lines and characters in Blood

lines(), split_whitespace() and char_count() give the three counts. Remember that len() counts bytes, not characters.

~~~blood
@derive(Copy, Eq, Show)
pub struct Stats { lines: u64, words: u64, chars: u64 }

pub fn stats(text: str) -> Stats {
    Stats { lines: text.lines().len(), words: text.split_whitespace().len(), chars: text.char_count() }
}
~~~

## Checked by

~~~blood
test "stats counts" {
    assert stats("a b\nc\n") == Stats { lines: 2, words: 3, chars: 6 }
}
~~~

## Result

stats("a b\nc\n") returns lines 2, words 3, chars 6.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
