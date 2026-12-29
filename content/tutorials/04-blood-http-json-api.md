---
title: "Blood HTTP JSON API: Build and Test a REST Service in Blood (unofficial)"
published: false
description: "Build a JSON HTTP API in Blood with @derive(http.Api): routes, JSON bodies, shared state, custom error status codes, and tests through a typed client without opening a socket."
tags: blood, http, api, tutorial
---

# Blood HTTP JSON API: Build and Test a REST Service in Blood

Blood ships an `http` package that can generate a router and a typed client from a service definition. In this tutorial we build a small notes API:

| Method | Path | What it does | Success |
|---|---|---|---|
| GET | `/notes` | list all notes | 200 |
| GET | `/notes/{id}` | get one note | 200, or 404 |
| POST | `/notes` | create a note from JSON | 201, or 422 |
| PATCH | `/notes/{id}` | mark a note done | 200, or 404 |
| DELETE | `/notes/{id}` | delete a note | 204, or 404 |

All code was compiled and tested with Blood v0.0.26, and the server was run and exercised with `curl`. Blood is pre-alpha; treat this as a learning project.

*Unofficial tutorial by The Drunk Kraken. Not affiliated with Anomaly or the Blood team.*

## 1. Add the http dependency

Create a project and declare the dependency in `package.blood`:

```sh
blood new notes && cd notes
```

```text
Package {
    name: "notes"
    entry: "notes.main"
    version: "0.1.0"
    toolchain: "0.0.26"
    deps: [
        Dep { name: "http", source: .Blood, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
    ]
    grants: [
        Grant { via: ["http", "schedule"], caps: [.Clock] }
        Grant { via: ["http", "tls"], caps: [.Fs] }
        Grant { via: ["http", "tls.io"], caps: [.Fs, .Net] }
    ]
}
```

The `http` package brings in other packages such as `schedule` and `tls`, and those need capability grants, which is why the `grants` entries are there. Then run `blood pkg lock` to create `package.lock`. The `entry` field tells `blood run` which function starts the program.

## 2. Define the data

```blood
@derive(std.Json, Eq, Show)
pub struct Note { id: u64, text: str, done: bool }

@derive(std.Json)
pub struct Note.Draft { text: str }
```

`@derive(std.Json)` generates encoding and decoding. `Note` is what the API returns. `Note.Draft` is what a client sends to create a note: just the text, because the server assigns the id and starts every note as not done.

```blood
let n = Note { id: 7, text: "buy rum", done: false }
let text = std.json.encode(n)
// text == "{\"id\":7,\"text\":\"buy rum\",\"done\":false}"
assert std.json.decode<Note>(text)? == n
```

## 3. Describe the routes as a service

```blood
@derive(http.Api)
pub service Notes {
    @http.get(path: "/notes")
    fn list() -> Vec<Note>

    @http.get(path: "/notes/{id}")
    fn get(id: u64) -> Note fails { ApiError }

    @http.post(path: "/notes", status: 201)
    @http.body(draft)
    fn add(draft: Note.Draft) -> Note fails { ApiError }

    @http.patch(path: "/notes/{id}")
    fn mark_done(id: u64) -> Note fails { ApiError }

    @http.delete(path: "/notes/{id}")
    fn remove(id: u64) -> () fails { ApiError }
}
```

A `service` declares operations without implementing them. `@derive(http.Api)` reads the `@http.*` attributes and generates:

- `Notes.Http.App`, the router that serves HTTP requests.
- `Notes.Http.Client`, a typed client with one method per operation.

Path parameters such as `{id}` map to parameters with the same name. `@http.body(draft)` says the JSON request body fills `draft`. `status: 201` changes the success status.

## 4. Errors and status codes

```blood
@derive(Copy, Eq, Show)
pub enum ApiError { NotFound, EmptyText }

impl http.Status for ApiError {
    fn status(e: Self) -> u16 {
        match e {
            .NotFound => 404,
            .EmptyText => 422,
        }
    }
}
```

Handlers list the errors they can raise with `fails`. Built-in errors already have a status: `std.NotFound` answers 404, and `std.Malformed` answers 400. For your own error type, implement `http.Status`. Here a missing note becomes 404 and an empty note becomes 422. Without the impl, the compiler refuses the program with *no impl of `http.Status` for `notes.ApiError`*.

## 5. Implement the service with a layer

A `layer` implements a service. Ours keeps the notes in memory, shared safely between requests with a mutex:

```blood
pub layer Notes.Memory: Notes {
    let items: std.sync.Shared<std.sync.Mutex<Vec<Note>>> = std.sync.Shared.new_mutex<Vec<Note>>([])

    fn list() -> Vec<Note> { std.sync.Shared.with_mutex(items, { xs => xs.clone() }) }

    fn get(id: u64) -> Note fails { ApiError } {
        let found = std.sync.Shared.with_mutex(items, { xs => xs.find({ n => n.id == id }) })
        found ?? fail .NotFound
    }

    fn add(draft: Note.Draft) -> Note fails { ApiError } {
        if draft.text.trim().is_empty() { fail .EmptyText }
        std.sync.Shared.with_mutex(items, { mut xs =>
            let made = Note { id: xs.len() + 1, text: draft.text.trim().clone(), done: false }
            xs.push(made.clone())
            made
        })
    }

    fn mark_done(id: u64) -> Note fails { ApiError } {
        std.sync.Shared.with_mutex(items, { mut xs =>
            let i = xs.find_index({ n => n.id == id }) ?? fail .NotFound
            xs[i].done = true
            xs[i].clone()
        })
    }

    fn remove(id: u64) -> () fails { ApiError } {
        std.sync.Shared.with_mutex(items, { mut xs =>
            let i = xs.find_index({ n => n.id == id }) ?? fail .NotFound
            xs.retain({ n => n.id != id })
        })
    }
}
```

- `std.sync.Shared.with_mutex` runs a closure while holding the lock. The closure receives `xs` for reading, or `mut xs` when it needs to change the list.
- `find` returns an `Option`; `?? fail .NotFound` raises our error when nothing matches.
- `find_index` gives the position, which lets `mark_done` update the note in place.
- `retain` keeps only the notes whose id is different. Blood's `Vec` has `swap_remove`, which changes order, and `retain`, which keeps it.

The ids are assigned as "current length plus one". That is fine for a demo, but after deletions a new note can reuse an id; a real app would keep a counter.

## Why services and layers fit an HTTP API

The **service** lists operations and routes, a **layer** implements them, and `provide` connects the two. Swapping `Notes.Memory` for a database-backed layer later would not change the routes. The typed client is generated from the same service as the router, so the tests exercise routing, JSON and error mapping exactly as a real client would. The mutex matters because a server can handle requests concurrently.

## 6. Serve it

```blood
pub fn main() -> u8 needs { std.sys.Host } {
    provide { Notes.Memory, Notes.Http.App } {
        std.sys.Stdio.eprintln("listening on http://localhost:8080/notes")
        try {
            http.serve(8080)?
            0
        } catch {
            std.sys.IoError { .. } => 1,
            conflict => 2,
        }
    }
}
```

`provide` connects the pieces: the in-memory layer implements `Notes`, and the generated app routes requests to it. `std.sys.Host` gives access to the host services a server needs.

## 7. Test through the typed client, without sockets

```blood
test "create, read, finish and delete" {
    provide { Notes.Memory, Notes.Http.App, http.Call.Loopback } {
        let api = Notes.Http.Client { base: "http://local" }
        let made = api.add(Note.Draft { text: "buy rum" })?
        assert made.id == 1 && !made.done
        assert api.get(made.id)? == made
        let done = api.mark_done(made.id)?
        assert done.done
        api.add(Note.Draft { text: "fix sail" })?
        assert api.list()?.len() == 2
        api.remove(made.id)?
        let left = api.list()?
        assert left.len() == 1 && left[0].text == "fix sail"
    }
}

test "missing note and empty text fail" {
    provide { Notes.Memory, Notes.Http.App, http.Call.Loopback } {
        let api = Notes.Http.Client { base: "http://local" }
        let missing: Option<Note> = try api.get(99)
        assert missing.is_none()
        let empty: Option<Note> = try api.add(Note.Draft { text: "   " })
        assert empty.is_none()
        let gone: Option<()> = try api.remove(42)
        assert gone.is_none()
    }
}
```

`http.Call.Loopback` sends the client's requests straight into the app, so the test goes through routing, JSON encoding and decoding, without opening a port. That makes the tests fast and safe to run in parallel.

```text
$ blood test
ok listed=0 picked=3 executed=3 passed=3 failed=0 skipped=0 refused=0
```

## 8. Run it and call it with curl

Start the server with `blood run`, then:

```text
$ curl -s -X POST localhost:8080/notes -H 'content-type: application/json' -d '{"text":"buy rum"}'
{"id":1,"text":"buy rum","done":false}

$ curl -s -X POST localhost:8080/notes -H 'content-type: application/json' -d '{"text":"fix sail"}'
{"id":2,"text":"fix sail","done":false}

$ curl -s -X PATCH localhost:8080/notes/1
{"id":1,"text":"buy rum","done":true}

$ curl -s -i localhost:8080/notes/9
HTTP/1.1 404 Not Found
{"title":"Not Found","status":404}

$ curl -s -i -X POST localhost:8080/notes -H 'content-type: application/json' -d '{"text":"  "}'
HTTP/1.1 422 Unprocessable Content
{"title":"Unprocessable Content","status":422}

$ curl -s -i -X DELETE localhost:8080/notes/1
HTTP/1.1 204 No Content

$ curl -s localhost:8080/notes
[{"id":2,"text":"fix sail","done":false}]
```

Error responses use `application/problem+json`.

## The full source

```blood
// notes-api: a JSON HTTP API in Blood. Tutorial code, unofficial, by The Drunk Kraken.
// Run: blood run   then curl localhost:8080/notes
namespace notes

@derive(std.Json, Eq, Show)
pub struct Note { id: u64, text: str, done: bool }

@derive(std.Json)
pub struct Note.Draft { text: str }

@derive(Copy, Eq, Show)
pub enum ApiError { NotFound, EmptyText }

@derive(http.Api)
pub service Notes {
    @http.get(path: "/notes")
    fn list() -> Vec<Note>

    @http.get(path: "/notes/{id}")
    fn get(id: u64) -> Note fails { ApiError }

    @http.post(path: "/notes", status: 201)
    @http.body(draft)
    fn add(draft: Note.Draft) -> Note fails { ApiError }

    @http.patch(path: "/notes/{id}")
    fn mark_done(id: u64) -> Note fails { ApiError }

    @http.delete(path: "/notes/{id}")
    fn remove(id: u64) -> () fails { ApiError }
}

impl http.Status for ApiError {
    fn status(e: Self) -> u16 {
        match e {
            .NotFound => 404,
            .EmptyText => 422,
        }
    }
}

pub layer Notes.Memory: Notes {
    let items: std.sync.Shared<std.sync.Mutex<Vec<Note>>> = std.sync.Shared.new_mutex<Vec<Note>>([])

    fn list() -> Vec<Note> { std.sync.Shared.with_mutex(items, { xs => xs.clone() }) }

    fn get(id: u64) -> Note fails { ApiError } {
        let found = std.sync.Shared.with_mutex(items, { xs => xs.find({ n => n.id == id }) })
        found ?? fail .NotFound
    }

    fn add(draft: Note.Draft) -> Note fails { ApiError } {
        if draft.text.trim().is_empty() { fail .EmptyText }
        std.sync.Shared.with_mutex(items, { mut xs =>
            let made = Note { id: xs.len() + 1, text: draft.text.trim().clone(), done: false }
            xs.push(made.clone())
            made
        })
    }

    fn mark_done(id: u64) -> Note fails { ApiError } {
        std.sync.Shared.with_mutex(items, { mut xs =>
            let i = xs.find_index({ n => n.id == id }) ?? fail .NotFound
            xs[i].done = true
            xs[i].clone()
        })
    }

    fn remove(id: u64) -> () fails { ApiError } {
        std.sync.Shared.with_mutex(items, { mut xs =>
            let i = xs.find_index({ n => n.id == id }) ?? fail .NotFound
            xs.retain({ n => n.id != id })
        })
    }
}

pub fn main() -> u8 needs { std.sys.Host } {
    provide { Notes.Memory, Notes.Http.App } {
        std.sys.Stdio.eprintln("listening on http://localhost:8080/notes")
        try {
            http.serve(8080)?
            0
        } catch {
            std.sys.IoError { .. } => 1,
            conflict => 2,
        }
    }
}

test "create, read, finish and delete" {
    provide { Notes.Memory, Notes.Http.App, http.Call.Loopback } {
        let api = Notes.Http.Client { base: "http://local" }
        let made = api.add(Note.Draft { text: "buy rum" })?
        assert made.id == 1 && !made.done
        assert api.get(made.id)? == made
        let done = api.mark_done(made.id)?
        assert done.done
        api.add(Note.Draft { text: "fix sail" })?
        assert api.list()?.len() == 2
        api.remove(made.id)?
        let left = api.list()?
        assert left.len() == 1 && left[0].text == "fix sail"
    }
}

test "missing note and empty text fail" {
    provide { Notes.Memory, Notes.Http.App, http.Call.Loopback } {
        let api = Notes.Http.Client { base: "http://local" }
        let missing: Option<Note> = try api.get(99)
        assert missing.is_none()
        let empty: Option<Note> = try api.add(Note.Draft { text: "   " })
        assert empty.is_none()
        let gone: Option<()> = try api.remove(42)
        assert gone.is_none()
    }
}

test "notes travel as JSON" {
    let n = Note { id: 7, text: "buy rum", done: false }
    let text = std.json.encode(n)
    assert text == "{\"id\":7,\"text\":\"buy rum\",\"done\":false}"
    assert std.json.decode<Note>(text)? == n
}
```

## Keep going

If you use an AI coding agent, the free **Blood AGENTS.md Lite** gives it the Blood rules it tends to get wrong: [download it free](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

**Blood Starter Templates** (USD 12) includes a tested JSON HTTP service to start from: [Blood Starter Templates](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene). The **Blood Recipes / Cookbook** (USD 11) has 52 tested recipes, including JSON and HTTP: [Blood Cookbook](https://whop.com/checkout/plan_E7XwVm8mVbmic?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene). Both are in the **Blood Everything Bundle** (USD 29): [Blood Everything Bundle](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

---

*Unofficial. Not affiliated with Anomaly or the Blood team. Targets Blood v0.0.26, which is pre-alpha. Disclosure: The Drunk Kraken sells unofficial Blood learning material.*
