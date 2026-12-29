---
title: "List files in a directory in Blood"
slug: list-directory
target_query: "blood list directory files"
source: "Blood Recipes / Cookbook, R33"
brand: "The Drunk Kraken"
unofficial: true
---

# List files in a directory in Blood

std.sys.Fs.list returns directory entries, each with a name field. Collect the names and sort them.

~~~blood
pub fn entries(dir: str) -> Vec<str> needs { std.sys.Fs } fails { std.sys.IoError } {
    let out: Vec<str> = []
    for e in std.sys.Fs.list(dir)? { out.push(e.name.clone()) }
    out.sort()
    out
}
~~~

## Checked by

~~~blood
test "directory listing" {
    provide { std.sys.MemFs } {
        std.sys.Fs.make_dir_all("d")?
        write("d/a.txt", "a")?
        write("d/b.txt", "b")?
        let names = entries("d")?
        assert names.len() == 2
    }
}
~~~

## Result

A directory with a.txt and b.txt lists ["a.txt", "b.txt"].

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
