---
title: "Read a JSON config file in Blood"
slug: json-config-file
target_query: "blood json config file defaults"
source: "Blood Starter Templates, 06-json-config"
brand: "The Drunk Kraken"
unofficial: true
---

# Read a JSON config file in Blood

Decode a JSON file into a struct with defaults. A missing file uses the defaults, and a partial file keeps defaults for missing fields.

~~~blood
// Try: blood run -- config.json
namespace conf

@derive(std.Json, Eq, Show)
pub struct Config {
    host: str = "127.0.0.1"
    port: u64 = 8080
    debug: bool = false
}

pub fn load(path: str) -> Config needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed, std.json.Bad } {
    if !(std.sys.Fs.exists(path)?) { return Config {} }
    std.json.decode<Config>(std.sys.Fs.read_text(path)?)?
}

pub fn describe(c: Config) -> str {
    let mode = if c.debug { "debug" } else { "normal" }
    "${c.host}:${c.port} ($mode)\n"
}

pub fn main() -> u8 needs { std.sys.Env, std.sys.Fs, std.sys.Stdio } {
    let args = std.os.args()
    let path = if args.len() > 0 { args[0].clone() } else { "config.json" }
    try {
        std.sys.Stdio.write_out(describe(load(path)?))?
        0
    } catch {
        std.sys.IoError { .. } => 1,
        std.Malformed { .. } => 1,
        std.json.Bad { .. } => {
            std.sys.Stdio.eprintln("conf: invalid JSON in $path")
            1
        },
    }
}

test "defaults when the file is missing" {
    provide { std.sys.MemFs } {
        assert load("config.json")? == Config { host: "127.0.0.1", port: 8080, debug: false }
    }
}

test "partial file keeps defaults" {
    provide { std.sys.MemFs } {
        std.sys.write_text("config.json", r#"{"port":9000}"#)?
        let c = load("config.json")?
        assert c.port == 9000 && c.host == "127.0.0.1"
        assert describe(c) == "127.0.0.1:9000 (normal)\n"
    }
}

test "broken JSON fails" {
    provide { std.sys.MemFs } {
        std.sys.write_text("config.json", "{nope")?
        let bad: Option<Config> = try load("config.json")
        assert bad.is_none()
    }
}
~~~

## Result

With no config.json, the program prints:

127.0.0.1:8080 (normal)

Run it with: blood run -- config.json

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
