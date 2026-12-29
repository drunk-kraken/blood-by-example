---
title: "Write and append to a file in Blood"
slug: write-append-file
target_query: "blood write file append"
source: "Blood Recipes / Cookbook, R31"
brand: "The Drunk Kraken"
unofficial: true
---

# Write and append to a file in Blood

std.sys.write_text replaces a file. To append, read the old content if the file exists and write the combined text.

~~~blood
pub fn append_line(path: str, line: str) needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    let old = if std.sys.Fs.exists(path)? { std.sys.Fs.read_text(path)? } else { "" }
    std.sys.write_text(path, "${old}${line}\n")?
}
~~~

## Checked by

~~~blood
test "append creates and extends" {
    provide { std.sys.MemFs } {
        append_line("log.txt", "one")?
        append_line("log.txt", "two")?
        assert read("log.txt")? == "one\ntwo\n"
    }
}
~~~

## Result

Appending "one" and "two" produces "one\ntwo\n".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
