---
title: "Using AI Coding Agents with Blood: Make Claude, Cursor and Copilot Write Code That Compiles (unofficial)"
published: false
description: "How to use AI coding agents with the new Blood language: why models write Rust-flavored Blood, how to set up AGENTS.md and the official skill, and a compiler-driven loop that fixes the usual mistakes."
tags: blood, ai, codingagents, tutorial
---

# Using AI Coding Agents with Blood

Blood went public on December 22, 2026. Most AI coding models finished training before that, so when you ask one for Blood code, it often produces something that looks like Rust, Go or TypeScript wearing a Blood costume: `let mut`, `Some(x)`, `format!`, `::` paths. The code reads plausibly and fails to compile.

The good news is that Blood's compiler is unusually helpful. Most of those mistakes come back with a message that names the fix. If you give an agent the right context and make it read compiler output, it can write correct Blood even without having learned the language. This tutorial shows a workflow for that.

Everything here targets Blood v0.0.26. The example program and its tests pass on that version, and every error message quoted was produced by it.

*Unofficial tutorial by The Drunk Kraken. Not affiliated with Anomaly or the Blood team.*

## 1. Why agents struggle with Blood

An agent predicts code from what it has seen. For a brand-new language, it has seen little or nothing, so it falls back on nearby languages. Blood's syntax is close enough to Rust that the fallback looks right at a glance. Typical results:

| The agent writes | Blood v0.0.26 replies |
|---|---|
| `let mut n: u64 = 0` | *`let mut` was removed; write `let` instead* |
| `Some(x)` | *unbound name: Some*, hint: *`Some(x)` is `.Some(x)`* |
| `std::text::join(...)` | *a path uses dots: `std.text.join`* |
| `"a" + b` | *`str` has no `+`: interpolate, or append to an owned copy* |
| `format!("{} {}", a, b)` | *unbound name: format*, hint: *write values into the string itself* |
| `s.to_lowercase()` | *no method `.to_lowercase` on `str`*, hint: *use `s.lower()`* |
| `xs.iter().map(\|x\| ...)` | *no method `.iter` on `std.Vec<u64>`* |
| `m.get(k).unwrap_or(0)` | *`std.Map.get` raises `std.NotFound`, which is not handled here*, hint: *`expr ?? fallback`* |

Read the right-hand column: almost every message tells the agent exactly what to change. That is the lever.

## 2. Give the agent Blood's own documentation

Blood installs its documentation with the compiler:

- `blood guide` prints the language guide.
- `blood guide list` lists topics such as ownership, effects, testing, style and traps.
- `blood guide std` shows standard library signatures.
- `blood map --sig 'std.text.*'` lists matching functions, for example `pub fn std.text.join(parts: Vec<str>, sep: str) -> str`.

A new project created with `blood new` already contains an `AGENTS.md` that points agents to these commands. Many coding agents read `AGENTS.md` automatically. If yours does not, paste its contents into the chat or the tool's rules file.

The Blood repository also includes an official agent skill in `skills/blood`, with a `SKILL.md`, example files and references on errors, the language and traps. The official README even suggests a setup prompt for coding agents: *"Set up Blood from https://github.com/anomalyco/blood and read its skill."*

## 3. Add a short rules file

On top of the official pointers, a compact list of "write this, not that" rules saves many round trips. The free Blood AGENTS.md Lite is one such list. Its core rules, shortened:

```text
- Start files with `namespace app`. No imports. Use dotted paths such as std.num.parse_u64(s), never ::.
- No trailing semicolons. Comments are // or ///.
- let x: u64 = 0 is mutable. Never write let mut.
- Enum values: .Some(x), .None, .Ok(v), .Err(e). Test with if x is .Some(v) { ... }.
- Strings: "hi $name", "${user.name}". Append with s.push(t).
- Lists: let xs: Vec<u64> = [1, 2]. Closures: xs.map { x => x * 2 }.
- Casts: x.to_u64(). Indices are u64. Length is v.len().
- Params borrow by default. Use mut x: T or move x: T and repeat it at the call.
- Signature: fn f(x: T) -> U needs { S } fails { E }. Raise with fail, propagate with ?, default with ??.
- Tests: test "works" { assert f() == 1 }. Fake services with provide { std.sys.MemFs } { ... }.
```

Keep the file short. Agents follow a page of precise rules better than a long essay.

## 4. Use a compiler-driven loop

The workflow that works best is simple:

1. **Ask for a small step.** One function or one feature at a time, with its tests.
2. **Run `blood test`.** It checks the selected tests and the code they reach.
3. **Paste the diagnostics back unchanged.** Do not paraphrase; the hints are the useful part.
4. **Ask the agent to fix only what the compiler reported.** This stops it from rewriting working code.
5. **Repeat until `blood test` passes**, then run `blood check` and `blood lint` at the end.

For machine-readable output, `blood --json check` prints `{ ok, diagnostics }`, which some agent setups can parse directly.

A prompt that fits this loop:

```text
You are editing a Blood v0.0.26 project. Read AGENTS.md first.
Implement <task> and add tests. Then I will run `blood test` and paste the output.
Change only what the diagnostics mention. Do not use Rust syntax.
If you are unsure about a standard library function, ask me to run
`blood map --sig 'std.text.*'` (or the relevant module) instead of guessing.
```

## 5. Example: a word frequency report

Here is a small task an agent might get: count words ignoring case, return the top N as `"word count"` lines, break ties alphabetically, and read the text from a file.

A Rust-flavored first draft might contain lines like these:

```blood
let w = raw.to_lowercase()
let seen = counts.get(w).unwrap_or(0)
rows.sort_by(|a, b| ...)
out.push(format!("{} {}", row.0, row.1))
```

Each line fails, with the messages in the table above. After the agent applies the hints, the working version is:

```blood
// Word frequency report, written with an AI coding agent and then fixed. Unofficial, by The Drunk Kraken.
namespace agents

pub fn word_counts(text: str) -> Map<str, u64> {
    let counts: Map<str, u64> = Map.new()
    for raw in text.split_whitespace() {
        let w = raw.lower()
        let seen = counts.lookup(w) ?? 0
        counts.insert(w, seen + 1)
    }
    counts
}

pub fn top(counts: Map<str, u64>, n: u64) -> Vec<str> {
    let rows = counts.entries()
    rows.sort_by { a, b =>
        if a.1 == b.1 { a.0.cmp(b.0) } else { b.1.cmp(a.1) }
    }
    let out: Vec<str> = []
    for row in rows {
        if out.len() == n { break }
        out.push("${row.0} ${row.1}")
    }
    out
}

pub fn report(path: str, n: u64) -> str needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    let text = std.sys.Fs.read_text(path)?
    std.text.join(top(word_counts(text), n), "\n")
}

test "counts words ignoring case" {
    let c = word_counts("Rum rum RUM sail")
    assert c.lookup("rum") == .Some(3)
}

test "top words, ties alphabetical" {
    let t = top(word_counts("b a b c a b"), 2)
    assert t == ["b 3", "a 2"]
}

test "report reads a file from memory" {
    provide { std.sys.MemFs } {
        std.sys.write_text("log.txt", "sail rum sail")?
        assert report("log.txt", 1)? == "sail 2"
    }
}
```

```text
$ blood test
ok listed=0 picked=3 executed=3 passed=3 failed=0 skipped=0 refused=0
```

Things worth pointing out to an agent in this example:

- `counts.lookup(w)` returns an `Option`, and `?? 0` supplies the default for a new word.
- `counts.entries()` returns pairs, accessed as `row.0` and `row.1`.
- `sort_by` takes a closure in braces: `{ a, b => ... }`.
- `report` declares `needs { std.sys.Fs }`, so the test can provide `std.sys.MemFs` and never touch the disk.
- The test names are sentences. A test whose name equals a function name is reported as a duplicate definition.

## 6. Check the agent, do not just trust it

Even when the code compiles, review it:

- **Behavior.** Passing tests only prove what the tests check. Ask for tests that cover edge cases: empty input, ties, missing files.
- **Version drift.** Blood is pre-alpha. If the agent learned anything about Blood from a blog post, it may be out of date. `blood --version` tells you what you run.
- **Security notes.** Blood's README says its cryptography and TLS are unaudited and not for production. Be careful if an agent suggests using them.
- **Ownership warnings.** The ownership checker has known gaps, so compiling is not a proof of memory safety.

## 7. Which tools

The workflow does not depend on a specific agent. It works with any tool that can read project files and run, or ask you to run, shell commands: Claude Code, Cursor, opencode, GitHub Copilot and others. What matters is that the agent sees the rules file and the compiler output.

## Keep going

Start with the free **Blood AGENTS.md Lite**, the rules file used above: [download it free](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

If you want more context for your agent, the **Blood AI Context Pack** (USD 12) adds a fuller standard library reference, a longer list of common mistakes, ready-made files for Cursor, Claude Code and opencode, and more compiled examples: [Blood AI Context Pack](https://whop.com/checkout/plan_5ZYZEAnVZLJKb?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene). It is included in the **Blood Everything Bundle** (USD 29), together with templates, the cookbook and the guides for Rust, Go and TypeScript developers: [Blood Everything Bundle](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

---

*Unofficial. Not affiliated with Anomaly or the Blood team. Targets Blood v0.0.26, which is pre-alpha. Product names of AI tools belong to their owners. Disclosure: The Drunk Kraken sells unofficial Blood learning material.*
