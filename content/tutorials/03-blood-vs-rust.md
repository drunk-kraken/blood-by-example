---
title: "Blood vs Rust: What Changes When You Move from Rust to Blood (unofficial)"
published: false
description: "A side-by-side Blood vs Rust comparison: mutability, imports, strings, Option, errors, iterators, ownership and testing, with Blood samples compiled on v0.0.26 and Rust samples compiled with rustc 1.85."
tags: blood, rust, programming, comparison
---

# Blood vs Rust: What Changes When You Move from Rust to Blood

Blood looks familiar if you write Rust. It has ownership, no garbage collector, enums, pattern matching, traits and derives. Then you type your first lines and the compiler rejects `let mut`, `Some(x)` and `std::...`. This article compares the two languages on the points where Rust habits break, using small programs that do the same thing in both.

How this was checked: every Blood sample below comes from one file whose six tests pass on Blood v0.0.26. The Rust equivalents were compiled and run with rustc 1.85.1. The compiler messages quoted for mistakes come from Blood v0.0.26 itself. Blood is pre-alpha and changes often, so treat this as a snapshot.

*Unofficial comparison by The Drunk Kraken. Not affiliated with Anomaly or the Blood team.*

## At a glance

| Topic | Rust | Blood v0.0.26 |
|---|---|---|
| Mutable local | `let mut n = 0;` | `let n: u64 = 0` |
| Paths | `std::num::...`, `use` | no imports, `std.num.parse_i64` |
| Strings | `String`, `&str`, `format!` | one `str`, `"$name"` |
| Concatenation | `+`, `push_str` | no `+`; interpolate or `push` |
| Option value | `Some(x)` | `.Some(x)` |
| Errors | `Result<T, E>`, `?` | `fails { E }`, `fail`, `?`, `??` |
| Casts | `x as u64` | `x.to_u64()` |
| Iterators | `xs.iter().map(\|x\| ...)` | `xs.map { x => ... }` |
| Lifetimes | `'a` annotations | none |
| Side effects | implicit | `needs { std.sys.Fs }` |
| Statement end | `;` | line break |

## 1. Mutability

Rust:

```rust
fn counter() -> u64 {
    let mut n: u64 = 0;
    n += 1;
    n
}
```

Blood:

```blood
pub fn counter() -> u64 {
    let n: u64 = 0
    n += 1
    n
}
```

In Blood, locals are mutable until they are borrowed. If you write `let mut n: u64 = 0`, the compiler answers: *`let mut` was removed; write `let` instead (locals are mutable until borrowed)*.

## 2. No imports, dotted paths

Rust code usually starts with `use` declarations and writes paths with `::`. Blood has no imports at all. Library functions are called by their full path with dots: `std.text.join`, `std.num.parse_u64`, `std.sys.Fs.read_text`. A few common names such as `Vec`, `Option`, `Map` and `Eq` are in the prelude and can be written bare.

Writing `std::num::parse_i64(tok)?` gives *a path uses dots: `std.num.parse_i64`*.

## 3. Strings

Rust:

```rust
fn shout(name: &str) -> String {
    format!("ahoy, {}", name).to_uppercase()
}
```

Blood:

```blood
pub fn shout(name: str) -> str {
    let s = "ahoy, $name"
    s.upper()
}
```

Blood has one string type, `str`, instead of the `String`/`&str` pair. Interpolation is part of the string syntax: `"$name"`, or `"${user.name}"` for expressions. There is no `format!` macro; writing `format!("{} {}", a, b)` fails with *unbound name: format*, and the hint tells you to write the values into the string itself.

`+` does not concatenate. `"ahoy, " + name` fails with *`str` has no `+`: interpolate, or append to an owned copy*.

## 4. Option

Rust:

```rust
fn first_even(xs: &[u64]) -> Option<u64> {
    xs.iter().copied().find(|x| x % 2 == 0)
}
```

Blood:

```blood
pub fn first_even(xs: Vec<u64>) -> Option<u64> {
    xs.find({ x => x % 2 == 0 })
}
```

`Option` exists in both, but Blood writes its values with a leading dot: `.Some(4)` and `.None`. `Some(xs[0])` fails with *unbound name: Some*, followed by the hint *`Some(x)` is `.Some(x)`*.

Notice also that Blood takes `Vec<u64>` directly. Parameters are borrowed by default, so there is no need to write a slice type for a read-only list.

## 5. Errors

Rust returns errors as values:

```rust
fn sum_text(text: &str) -> Result<i64, std::num::ParseIntError> {
    let mut t = 0;
    for tok in text.split_whitespace() {
        t += tok.parse::<i64>()?;
    }
    Ok(t)
}
```

Blood declares them:

```blood
pub fn sum_text(text: str) -> i64 fails { std.Malformed, std.Overflow } {
    let total: i64 = 0
    for tok in text.split_whitespace() {
        total += std.num.parse_i64(tok)?
    }
    total
}
```

The `?` operator will feel familiar: it passes a failure to the caller. The difference is where the error lives. In Rust it is part of the return type. In Blood it is listed in the `fails` clause, and the success value is returned directly. Blood adds `??` for defaults (`parse_port(text) ?? 8080`) and `try { ... } catch { ... }` for handling errors by case. You can define your own errors as enums.

## 6. Iterators and closures

Rust:

```rust
fn doubled(xs: &[u64]) -> Vec<u64> {
    xs.iter().map(|x| x * 2).collect()
}
```

Blood:

```blood
pub fn doubled(xs: Vec<u64>) -> Vec<u64> {
    xs.map { x => x * 2 }
}
```

Blood has no `.iter()` on `Vec`. The methods `map`, `filter`, `fold` and `find` are called on the list itself, and closures use `{ x => ... }` syntax. `xs.iter().map(|x| x * 2)` fails with *no method `.iter` on `std.Vec<u64>`*. For loops, `for x in xs` walks a list directly.

## 7. Ownership without lifetimes

Both languages track ownership at compile time and have no garbage collector. The visible difference is syntax.

In Rust, references are written `&T` and `&mut T`, and functions that return references sometimes need lifetime annotations.

In Blood, the access mode is part of the parameter and is repeated at the call site:

- `x: T` borrows for reading.
- `mut x: T` borrows for writing; the call is `f(mut x)`.
- `move x: T` takes ownership; the call is `f(move x)`.

There are no lifetime parameters. The checker works out where a borrowed view came from. Values that are not `Copy` are moved, and `.clone()` makes an explicit copy. Blood's README notes that the ownership checker still has known gaps, which fits a pre-alpha language.

## 8. Casts and conversions

Rust uses `as`: `x as u64`. Blood has no `as`; you call a conversion method such as `x.to_u64()`. Conversions never trap, but a value that does not fit wraps, so clamp first when that matters: `std.num.max(n, 0).to_u64()`.

## 9. Effects and testing

This is where Blood differs most in day-to-day code. A function that reads files says so:

```blood
pub fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "page size from memory" {
    provide { std.sys.MemFs } {
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

In Rust you would usually inject a trait object or a generic reader to make this testable. In Blood the file system is a service, and `provide { std.sys.MemFs }` replaces it with an in-memory version for the test. The same pattern covers captured standard output, a test environment and a deterministic task scheduler.

Tests themselves look similar: `test "name" { assert ... }` in Blood, `#[test]` functions in Rust. Blood also has property-based testing built in.

## 10. Tooling

| Task | Rust | Blood |
|---|---|---|
| New project | `cargo new` | `blood new` |
| Check | `cargo check` | `blood check` |
| Test | `cargo test` | `blood test` |
| Run | `cargo run` | `blood run` |
| Docs | docs.rs, `rustup doc` | `blood guide`, `blood map --sig` |

Blood emphasizes incremental checks: `blood check` reuses earlier results, and `blood test` skips tests whose results cannot have changed.

## Which one should you use?

For production systems today, Rust has a stable language, a huge ecosystem and years of hardening. Blood is pre-alpha, promises no backward compatibility before 1.0, and its own README says its cryptography and TLS are unaudited and not for production.

Blood is interesting if you want to explore a language designed around fast incremental checks, explicit effects and built-in testing, or if you simply enjoy learning new systems languages early. The two are close enough that Rust experience helps, as long as you let the compiler correct the habits above.

## The Blood comparison file

```blood
// Blood side of the "Blood vs Rust" comparison. Unofficial, by The Drunk Kraken.
namespace vsrust

// Variables are mutable by default; there is no "let mut".
pub fn counter() -> u64 {
    let n: u64 = 0
    n += 1
    n
}

// No imports: dotted paths. No "+", interpolation or push.
pub fn shout(name: str) -> str {
    let s = "ahoy, $name"
    s.upper()
}

// Option values carry a leading dot.
pub fn first_even(xs: Vec<u64>) -> Option<u64> {
    xs.find({ x => x % 2 == 0 })
}

// Errors are declared with "fails" and propagated with "?".
pub fn sum_text(text: str) -> i64 fails { std.Malformed, std.Overflow } {
    let total: i64 = 0
    for tok in text.split_whitespace() {
        total += std.num.parse_i64(tok)?
    }
    total
}

// Closures go straight into the call.
pub fn doubled(xs: Vec<u64>) -> Vec<u64> {
    xs.map { x => x * 2 }
}

// Host access is a declared service, replaceable in tests.
pub fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "counts" { assert counter() == 1 }
test "shouts" { assert shout("crew") == "AHOY, CREW" }
test "first even" {
    assert first_even([1, 3, 4]) == .Some(4)
    assert first_even([1, 3]).is_none()
}
test "sum text" {
    assert sum_text("1 2 3")? == 6
    let bad: Option<i64> = try sum_text("1 x")
    assert bad.is_none()
}
test "doubles every item" { assert doubled([1, 2]) == [2, 4] }
test "page size from memory" {
    provide { std.sys.MemFs } {
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

## Keep going

The free **Blood AGENTS.md Lite** is a short list of Blood rules, including the Rust habits above, that you can put in a project for your coding agent: [get it free](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

For the full mapping, the **Blood Cheat Sheet for Rust Developers** (USD 7) puts Rust and Blood side by side: [Rust cheat sheet](https://whop.com/checkout/plan_fG5EIGqIBDe2W?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene). There are also guides for [Go developers](https://whop.com/checkout/plan_fqKehvRFXdwo4?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene) and [TypeScript developers](https://whop.com/checkout/plan_7Qd9cQWQNlztj?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene) (USD 7 each). The **Blood Everything Bundle** (USD 29) includes all of them plus templates, the cookbook and the AI Context Pack: [Blood Everything Bundle](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

---

*Unofficial. Not affiliated with Anomaly or the Blood team. Targets Blood v0.0.26, which is pre-alpha. Rust is a trademark of the Rust Foundation; this article is not affiliated with it either. Disclosure: The Drunk Kraken sells unofficial Blood learning material.*
