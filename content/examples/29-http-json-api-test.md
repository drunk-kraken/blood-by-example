---
title: "Test an HTTP JSON API in Blood without sockets"
slug: http-json-api-test
target_query: "blood http server json api test"
source: "Blood Recipes / Cookbook, R51"
brand: "The Drunk Kraken"
unofficial: true
---

# Test an HTTP JSON API in Blood without sockets

Derive http.Api on a service to generate a router and a typed client. http.Call.Loopback sends client requests straight to the app.

~~~blood
@derive(std.Json, Eq, Show)
pub struct Health { status: str, version: str }

@derive(http.Api)
pub service Api {
    @http.get(path: "/health")
    fn health() -> Health

    @http.get(path: "/echo/{word}")
    fn echo(word: str) -> str
}

pub layer Api.Live: Api {
    fn health() -> Health { Health { status: "ok", version: "0.0.26" } }
    fn echo(word: str) -> str { "you said $word" }
}
~~~

## Checked by

~~~blood
test "typed client over loopback" {
    provide { Api.Live, Api.Http.App, http.Call.Loopback } {
        let client = Api.Http.Client { base: "http://local" }
        assert client.health()?.status == "ok"
        assert client.echo("ahoy")? == "you said ahoy"
    }
}
~~~

## Result

The health endpoint returns status "ok", and echo("ahoy") returns "you said ahoy".

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
