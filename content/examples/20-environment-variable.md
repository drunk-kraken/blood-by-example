---
title: "Read an environment variable in Blood"
slug: environment-variable
target_query: "blood environment variable"
source: "Blood Recipes / Cookbook, R36"
brand: "The Drunk Kraken"
unofficial: true
---

# Read an environment variable in Blood

std.sys.Env.var returns Option<str>. Use ?? for a default. Tests can set variables with std.sys.Env.Test.

~~~blood
pub fn env_or(name: str, fallback: str) -> str needs { std.sys.Env } {
    std.sys.Env.var(name) ?? fallback.clone()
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

env_or("PORT", "8080") returns "9000" when PORT=9000, and "8080" when PORT is missing.

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
