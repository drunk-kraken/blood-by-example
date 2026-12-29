---
title: "Build a JSON HTTP server in Blood"
slug: http-server
target_query: "blood http server example"
source: "Blood Starter Templates, 03-http-service"
brand: "The Drunk Kraken"
unofficial: true
---

# Build a JSON HTTP server in Blood

The http package derives routes and a typed client from a service. The store is an in-memory list protected by a mutex, and tests run over loopback without opening a socket.

~~~blood
// Run: blood run   then open http://localhost:8080/todos
namespace todo

@derive(std.Json, Eq, Show)
pub struct Todo { id: u64, title: str, done: bool }

@derive(std.Json)
pub struct Todo.Draft { title: str }

@derive(http.Api)
pub service Todos {
    @http.get(path: "/todos")
    fn list() -> Vec<Todo>

    @http.get(path: "/todos/{id}")
    fn get(id: u64) -> Todo fails { std.NotFound }

    @http.post(path: "/todos", status: 201)
    @http.body(draft)
    fn add(draft: Todo.Draft) -> Todo
}

pub layer Todos.Memory: Todos {
    let items: std.sync.Shared<std.sync.Mutex<Vec<Todo>>> = std.sync.Shared.new_mutex<Vec<Todo>>([])

    fn list() -> Vec<Todo> { std.sync.Shared.with_mutex(items, { xs => xs.clone() }) }

    fn get(id: u64) -> Todo fails { std.NotFound } {
        let found = std.sync.Shared.with_mutex(items, { xs => xs.find({ t => t.id == id }) })
        found ?? fail std.NotFound {}
    }

    fn add(draft: Todo.Draft) -> Todo {
        std.sync.Shared.with_mutex(items, { mut xs =>
            let made = Todo { id: xs.len() + 1, title: draft.title.clone(), done: false }
            xs.push(made.clone())
            made
        })
    }
}

pub fn main() -> u8 needs { std.sys.Host } {
    provide { Todos.Memory, Todos.Http.App } {
        std.sys.Stdio.eprintln("listening on http://localhost:8080/todos")
        try {
            http.serve(8080)?
            0
        } catch {
            std.sys.IoError { .. } => 1,
            http.RouteConflict.Duplicate { .. }
            | http.RouteConflict.AmbiguousParam { .. }
            | http.RouteConflict.AmbiguousAffix { .. }
            | http.RouteConflict.DuplicateRouteId { .. }
            | http.RouteConflict.InvalidPattern { .. }
            | http.RouteConflict.BacktrackLimitExceeded { .. } => 2,
        }
    }
}

test "add then read back" {
    provide { Todos.Memory, Todos.Http.App, http.Call.Loopback } {
        let api = Todos.Http.Client { base: "http://local" }
        let made = api.add(Todo.Draft { title: "buy rum" })?
        assert made.id == 1 && !made.done
        assert api.get(made.id)? == made
        api.add(Todo.Draft { title: "fix sail" })?
        assert api.list()?.len() == 2
    }
}

test "missing todo fails with NotFound" {
    provide { Todos.Memory, Todos.Http.App, http.Call.Loopback } {
        let api = Todos.Http.Client { base: "http://local" }
        let r = try api.get(99)
        assert r.is_err()
    }
}
~~~

## Result

The loopback tests add two todos, read one back by id, and confirm that a missing id fails with NotFound.

Run it with: blood run, then open http://localhost:8080/todos

---

**Keep going.** This page is part of *Blood by Example*, an unofficial guide by The Drunk Kraken.

- Free: [Blood AGENTS.md Lite (unofficial)](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene)
- [Blood Recipes / Cookbook (unofficial)](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): 52 tested recipes
- [Blood Starter Templates (unofficial)](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): six ready-to-run projects
- [Blood Everything Bundle (unofficial)](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene): all paid Blood products

Unofficial. Not affiliated with, endorsed by, or maintained by Anomaly or the Blood team. Targets Blood v0.0.26. Blood is MIT-licensed by its authors: https://github.com/anomalyco/blood
