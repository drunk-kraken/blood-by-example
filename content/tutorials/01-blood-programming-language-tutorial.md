---
title: "Blood Programming Language Tutorial: Your First Hour with Blood v0.0.26 (unofficial)"
published: false
description: "A hands-on Blood programming language tutorial: install, project layout, variables, structs, enums, errors and tests, with every code sample compiled on Blood v0.0.26."
tags: blood, programming, tutorial, systemsprogramming
cover_image:
---

# Blood Programming Language Tutorial: Your First Hour with Blood v0.0.26

Blood is a new general-purpose systems language from Anomaly, the team behind opencode. It went public on December 22, 2026, compiles to native code and WebAssembly, checks ownership at compile time without a garbage collector and without lifetime annotations, and ships with libraries for HTTP, SQL, native UI and more. It is also **pre-alpha**: the README warns that it will change a lot and has no backward compatibility before 1.0.

That combination makes Blood fun to explore and awkward to learn from an AI assistant. Most coding models were trained before Blood existed, so they tend to answer Blood questions with Rust or TypeScript syntax that does not compile. This tutorial sticks to code that was compiled and tested with the official Blood v0.0.26 toolchain. If your `blood --version` prints something else, trust the compiler and `blood guide` over this page.

*Unofficial tutorial by The Drunk Kraken. Not affiliated with Anomaly or the Blood team.*

## 1. Install Blood

On macOS and Linux, the official installer is a shell script from the Blood repository:

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

Linux x86-64 needs glibc 2.27 or newer and Clang 16 or newer. macOS needs Apple Silicon and the Xcode Command Line Tools. Windows support is experimental. Blood sends no usage data and does not check for updates on its own; `blood update` installs a newer release when you ask for it.

## 2. Create a project

```sh
blood new tour && cd tour
blood test
blood run
```

A new project has three files that matter:

- `package.blood` describes the package: its name, version and entry point.
- `main.blood` holds the code.
- `AGENTS.md` is a short note telling coding agents where to find the built-in docs.

The generated `main.blood` looks like this:

```blood
namespace bhello

pub fn greet() -> str {
    "hello from bhello\n"
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out(greet())?
}

test "greets" {
    assert greet() == "hello from bhello\n"
}
```

Three habits show up immediately:

1. **Every file starts with a `namespace`.** There are no imports. You call library functions by their full dotted path, such as `std.sys.Stdio.write_out`.
2. **No semicolons.** Statements end at the line break.
3. **Side effects are declared.** `main` says `needs { std.sys.Stdio }` because it writes to the terminal, and `fails { std.sys.IoError }` because writing can fail.

## 3. Variables and types

```blood
pub fn counter() -> u64 {
    let n: u64 = 0
    n += 1
    n
}
```

Locals are mutable by default. Writing `let mut n` is an error, and the compiler says so plainly: *`let mut` was removed; write `let` instead*.

Number literals need a type when nothing else tells the compiler which one you mean, so `let n: u64 = 0` or `0u64` both work. Integer types are `u8` to `u64` and `i8` to `i64`. Arithmetic is checked: an overflow traps instead of wrapping silently.

## 4. Functions and strings

```blood
pub fn greet(name: str) -> str {
    "Ahoy, $name!"
}
```

The return type comes after `->`, and the last expression of the body is the return value. Strings interpolate with `$name`, or `${expression}` for anything longer than a name. There is one string type, `str`.

A common surprise: `+` does not join strings. If you write `"ahoy, " + name`, Blood v0.0.26 answers *`str` has no `+`: interpolate, or append to an owned copy*. To append, use `s.push(other)`.

## 5. Structs and methods

```blood
@derive(Copy, Eq, Show)
pub struct Point { x: i64, y: i64 }

pub fn Point.sum(p: Point) -> i64 { p.x + p.y }
```

`@derive` generates common behavior. `Copy` lets values be copied instead of moved, `Eq` enables `==`, and `Show` lets the value be printed or interpolated. A method is a function whose name starts with the type: `Point.sum` takes a `Point` first and is called as `p.sum()`.

## 6. Enums and pattern matching

```blood
@derive(Copy, Eq, Show)
pub enum Light { Red, Yellow, Green }

pub fn word(l: Light) -> str {
    match l {
        .Red => "stop",
        .Yellow => "slow",
        .Green => "go",
    }
}
```

Enum values are written with a leading dot when the type is known: `.Yellow`, `.Some(x)`, `.None`. Writing `Some(x)` the Rust way fails with *unbound name: Some*, and the hint tells you to write `.Some(x)`. `match` must cover every variant.

You can also test a pattern inline:

```blood
if result is .Some(v) {
    // v is bound here
}
```

## 7. Errors: `fails`, `fail`, `?` and `??`

Blood does not return errors as values the way Go does, and it does not use `Result` as the default style the way Rust does. A function lists the errors it can raise:

```blood
@derive(Copy, Eq, Show)
pub enum PortError { NotANumber, OutOfRange }

pub fn parse_port(text: str) -> u64 fails { PortError } {
    let n = std.num.parse_u64(text.trim()) ?? fail .NotANumber
    if n > 65535 { fail .OutOfRange }
    n
}

pub fn port_or(text: str, fallback: u64) -> u64 {
    parse_port(text) ?? fallback
}
```

- `std.num.parse_u64` returns an `Option`. `?? fail .NotANumber` turns "missing" into a raised error.
- `fail .OutOfRange` raises an error.
- `?` would pass an error up to the caller.
- `??` supplies a default when a call fails or returns nothing.

Errors are ordinary enums or structs, so you can define your own, as `PortError` does here.

## 8. Tests live next to the code

```blood
test "errors" {
    assert parse_port(" 443 ")? == 443
    assert port_or("nope", 8080) == 8080
    assert port_or("70000", 8080) == 8080
}
```

Run `blood test`. Inside a test you can use `?` without declaring `fails`; a propagated error fails the test. One detail worth knowing: a test name shares the namespace with functions, so `test "greets"` next to `pub fn greet` is fine, but a test named exactly like a function is reported as a duplicate definition.

Blood also supports property-based tests, where the test receives generated input and failures are shrunk to a small example, and model checking through the `verify` library.

## 9. Services: replace the outside world in tests

Functions that touch files, the clock, the environment or standard output declare it with `needs`. Tests can then provide a fake:

```blood
fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "read the page size from a file" {
    provide { std.sys.MemFs } {
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

This example comes from the official Blood README. The test never touches the disk: `std.sys.MemFs` is an in-memory file system. The same idea works for captured standard output and a test environment.

## 10. The complete tour program

Here is the full `main.blood` used for this tutorial. All four tests pass on Blood v0.0.26, and `blood run` prints `Ahoy, crew!`.

```blood
namespace tour

pub fn greet(name: str) -> str {
    "Ahoy, $name!"
}

@derive(Copy, Eq, Show)
pub struct Point { x: i64, y: i64 }

pub fn Point.sum(p: Point) -> i64 { p.x + p.y }

@derive(Copy, Eq, Show)
pub enum Light { Red, Yellow, Green }

pub fn word(l: Light) -> str {
    match l {
        .Red => "stop",
        .Yellow => "slow",
        .Green => "go",
    }
}

@derive(Copy, Eq, Show)
pub enum PortError { NotANumber, OutOfRange }

pub fn parse_port(text: str) -> u64 fails { PortError } {
    let n = std.num.parse_u64(text.trim()) ?? fail .NotANumber
    if n > 65535 { fail .OutOfRange }
    n
}

pub fn port_or(text: str, fallback: u64) -> u64 {
    parse_port(text) ?? fallback
}

pub fn main() -> u8 needs { std.sys.Stdio } {
    try {
        std.sys.Stdio.write_out("${greet("crew")}\n")?
        0
    } catch {
        std.sys.IoError { .. } => 1,
    }
}

test "greets" {
    assert greet("Ada") == "Ahoy, Ada!"
}

test "struct method" {
    assert Point.sum(Point { x: 2, y: 3 }) == 5
}

test "enum match" {
    assert word(.Yellow) == "slow"
}

test "errors" {
    assert parse_port(" 443 ")? == 443
    assert port_or("nope", 8080) == 8080
    assert port_or("70000", 8080) == 8080
}
```

## 11. Where to look things up

- `blood guide` prints the built-in language guide; `blood guide list` shows every topic, including ownership, effects, testing and traps.
- `blood map --sig 'std.text.*'` lists standard library signatures.
- `blood check` type-checks, and `blood lint` runs style and soundness lints.
- The official repository is [github.com/anomalyco/blood](https://github.com/anomalyco/blood) (MIT license), and it includes an agent skill for Blood.

## Common first-hour mistakes

| You wrote | Blood v0.0.26 says | Write instead |
|---|---|---|
| `let mut n = 0` | `let mut` was removed | `let n: u64 = 0` |
| `Some(x)` | unbound name: Some | `.Some(x)` |
| `std::text::join` | a path uses dots | `std.text.join` |
| `"a" + b` | `str` has no `+` | `"a$b"` or `s.push(b)` |
| `x as u64` | no `as` casts | `x.to_u64()` |
| `xs.iter().map(...)` | no method `.iter` | `xs.map { x => ... }` |

## Keep going

If you want a short reference to keep next to your editor, the free **Blood AGENTS.md Lite** lists the rules above in a form you can drop into a project for your coding agent: [get it free](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

If you want the longer route, the **Blood Everything Bundle** (USD 29) collects six unofficial Blood products: the AI Context Pack, the cheat sheet for Rust developers, migration guides for Go and TypeScript developers, six starter templates and a cookbook of 52 tested recipes: [Blood Everything Bundle](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

---

*Unofficial. Not affiliated with Anomaly or the Blood team. Targets Blood v0.0.26, which is pre-alpha. Blood is MIT-licensed by its authors. Disclosure: The Drunk Kraken sells unofficial Blood learning material.*
