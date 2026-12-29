---
title: "Share code between packages in a Blood workspace"
slug: workspace-library-app
target_query: "blood workspace library dependency"
source: "Blood Starter Templates, 05-workspace"
brand: "The Drunk Kraken"
unofficial: true
---

# Share code between packages in a Blood workspace

A workspace lists member packages. An app depends on a local library with a path dependency and calls its public functions by package name.

~~~blood
// From the workspace root: blood run -- "ada lovelace"
namespace app

pub fn render(args: Vec<str>) -> str {
    let input = std.text.join(args, " ")
    "${textkit.title_case(input)} [${textkit.initials(input)}]\n"
}

pub fn main() -> u8 needs { std.sys.Env, std.sys.Stdio } {
    try {
        std.sys.Stdio.write_out(render(std.os.args()))?
        0
    } catch {
        std.sys.IoError { .. } => 1,
    }
}

test "renders title and initials" {
    assert render(["ada", "lovelace"]) == "Ada Lovelace [AL]\n"
}
~~~

## Result

blood run app.main -- "ada lovelace" prints:

Ada Lovelace [AL]

From the workspace root: blood run app.main -- "ada lovelace"

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
