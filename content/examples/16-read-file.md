---
title: "Read a text file in Blood"
slug: read-file
target_query: "blood read file"
source: "Blood Recipes / Cookbook, R29"
brand: "The Drunk Kraken"
unofficial: true
---

# Read a text file in Blood

std.sys.Fs.read_text reads a whole file and fails with IoError or Malformed. Functions that use it declare needs { std.sys.Fs }.

~~~blood
pub fn read(path: str) -> str needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    std.sys.Fs.read_text(path)?
}
~~~

## Checked by

~~~blood
test "write then read" {
    provide { std.sys.MemFs } {
        write("notes.txt", "hello\n")?
        assert read("notes.txt")? == "hello\n"
    }
}

test "append creates and extends" {
    provide { std.sys.MemFs } {
        append_line("log.txt", "one")?
        append_line("log.txt", "two")?
        assert read("log.txt")? == "one\ntwo\n"
    }
}
~~~

## Result

After writing "hello\n" to notes.txt, read("notes.txt") returns "hello\n" (tested on the in-memory file system).

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
