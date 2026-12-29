---
title: "Read standard input in Blood"
slug: read-stdin
target_query: "blood read stdin"
source: "Blood Recipes / Cookbook, R35"
brand: "The Drunk Kraken"
unofficial: true
---

# Read standard input in Blood

std.sys.Stdio.read_in appends to a Bytes buffer and returns 0 at end of input. Convert the buffer to text with to_str().

~~~blood
pub fn read_stdin() -> str needs { std.sys.Stdio } fails { std.sys.IoError, std.Malformed } {
    let buf = std.bytes.Bytes.new()
    while std.sys.Stdio.read_in(mut buf)? > 0 { }
    buf.to_str()?
}
~~~

## Checked by

~~~blood
test "stdin and env fakes" {
    provide { std.sys.Stdio.Capture, std.sys.Env.Test } {
        std.sys.Stdio.Capture.feed_text("from stdin")
        assert read_stdin()? == "from stdin"
        std.sys.Env.Test.set("PORT", "9000")
        assert env_or("PORT", "8080") == "9000"
        assert env_or("MISSING", "8080") == "8080"
    }
}
~~~

## Result

With "from stdin" fed to the captured input, read_stdin() returns "from stdin".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
