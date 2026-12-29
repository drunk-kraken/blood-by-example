---
title: "Parse command-line arguments in Blood"
slug: command-line-arguments
target_query: "blood command line arguments flags cli"
source: "Blood Starter Templates, 01-cli-app"
brand: "The Drunk Kraken"
unofficial: true
---

# Parse command-line arguments in Blood

The standard library includes a cli package. Derive cli.Command on a struct to describe flags and positional arguments, then parse std.os.args().

~~~blood
// Try: blood run -- --shout --times 3 Ada
namespace greet

@derive(cli.Command)
pub struct Args {
    @cli.Command(short: "s", help: "Print in upper case")
    shout: bool,
    @cli.Command(short: "t", help: "How many times to greet", default: "1")
    times: u64,
    @cli.Command(positional: true, help: "Who to greet")
    name: str,
}

pub fn render(a: Args) -> str {
    let line = "Ahoy, ${a.name}!"
    let text = if a.shout { line.upper() } else { line }
    let out = ""
    for _ in 0..a.times { out.push("$text\n") }
    out
}

pub fn main() -> u8 needs { std.sys.Env, std.sys.Stdio } {
    try {
        let a = cli.parse<Args>(std.os.args())?
        std.sys.Stdio.write_out(render(a))?
        0
    } catch {
        std.sys.IoError { .. } => 1,
        usage => cli.report(usage),
    }
}

test "plain greeting" {
    let a = cli.parse<Args>(["Ada"])?
    assert render(a) == "Ahoy, Ada!\n"
}

test "shout and repeat" {
    let a = cli.parse<Args>(["-s", "-t", "2", "Bo"])?
    assert render(a) == "AHOY, BO!\nAHOY, BO!\n"
}

test "captured stdout" {
    provide { std.sys.Env.Test, std.sys.Stdio.Capture } {
        let a = cli.parse<Args>(["Cy"])?
        std.sys.Stdio.write_out(render(a))?
        assert std.sys.Stdio.Capture.stdout_text()? == "Ahoy, Cy!\n"
    }
}
~~~

## Result

blood run -- --shout --times 2 Bo prints:

AHOY, BO!
AHOY, BO!

Run it with: blood run -- --shout --times 2 Bo

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
