---
title: "Build a CLI in Blood: Flags, Files, Exit Codes and Tests (unofficial)"
published: false
description: "Build a small command-line notes app in Blood step by step: typed flags with the cli package, file storage, custom errors, exit codes and tests that never touch the disk."
tags: blood, cli, programming, tutorial
---

# Build a CLI in Blood: Flags, Files, Exit Codes and Tests

Command-line tools are a good first real project in a new language. They touch argument parsing, files, text handling, errors and exit codes, and you can check every piece with a test. In this tutorial we build `logbook`, a tiny notes app:

```sh
blood run -- add "buy rum"
blood run -- add "fix sail" --tag ship
blood run -- list
blood run -- list --tag ship
blood run -- count
```

Everything below was compiled, tested and run with Blood v0.0.26. Blood is pre-alpha, so later versions may rename things; when in doubt, `blood guide` and the compiler win.

*Unofficial tutorial by The Drunk Kraken. Not affiliated with Anomaly or the Blood team.*

## Setup

```sh
blood new logbook && cd logbook
```

## How a CLI is organized in Blood

The finished program has four layers: argument parsing with `cli`, pure logic such as `format_note`, file access declared with `needs { std.sys.Fs }`, and `main`, which prints results and turns errors into exit codes. Because effects show up in signatures, tests can replace the file system with `std.sys.MemFs` and never touch `logbook.txt`. Exit codes follow convention: 0 for success, 1 for a file error, 2 for bad input.

## Step 1: describe the arguments as a struct

Blood's standard library includes a `cli` package. You describe the command line with a struct and derive `cli.Command`; the parser and the `--help` text are generated from it.

```blood
@derive(cli.Command)
pub struct Args {
    @cli.Command(positional: true, help: "add, list or count")
    command: str,
    @cli.Command(positional: true, help: "Text of the note (for add)", default: "")
    text: str,
    @cli.Command(short: "t", help: "Tag for the note, or filter when listing", default: "")
    tag: str,
}
```

- `positional: true` makes a field take the next bare argument.
- `short: "t"` gives the flag a one-letter form, so `-t ship` and `--tag ship` both work.
- `default: ""` makes a field optional. Without it, `logbook list` would fail because no note text was given.

Running `blood run -- --help` prints:

```text
Usage: args [OPTIONS] <COMMAND> [TEXT]

Arguments:
  <COMMAND>  add, list or count
  [TEXT]     Text of the note (for add) [default: ""]

Options:
  -t, --tag <TAG>  Tag for the note, or filter when listing [default: ""]
  -h, --help       Print help
```

Parse with `cli.parse<Args>(std.os.args())`. It fails with a usage error when the arguments do not match, and `cli.report` prints that error and returns an exit code.

## Step 2: format a note

A note is stored as one line. If it has a tag, the tag goes in front in brackets.

```blood
pub fn format_note(text: str, tag: str) -> str {
    if tag.is_empty() { text.clone() } else { "[$tag] $text" }
}
```

`if` is an expression, so it can be the body of the function. Parameters are borrowed by default, which is why the branches return owned copies with `.clone()` or build a new string with interpolation.

## Step 3: save notes to a file

```blood
pub const FILE: str = "logbook.txt"

pub fn add_note(text: str, tag: str) -> str needs { std.sys.Fs } fails { CliError, std.sys.IoError, std.Malformed } {
    if text.trim().is_empty() { fail .EmptyNote }
    let old = if std.sys.Fs.exists(FILE)? { std.sys.Fs.read_text(FILE)? } else { "" }
    let line = format_note(text.trim(), tag)
    std.sys.write_text(FILE, "${old}${line}\n")?
    "added: $line\n"
}
```

A few things to notice:

- Constants need a type: `pub const FILE: str = "logbook.txt"`.
- The function declares `needs { std.sys.Fs }`. Anything that calls it must also have file-system access, or provide a replacement.
- `std.sys.Fs.read_text` can fail with `std.sys.IoError` or `std.Malformed` (when the file is not UTF-8). Both are listed in `fails`, and `?` passes them up.
- To append, the function reads the old content if the file exists and writes the combined text.

## Step 4: read notes back

```blood
pub fn entries(tag: str) -> Vec<str> needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    if !std.sys.Fs.exists(FILE)? { return [] }
    let out: Vec<str> = []
    for line in std.sys.Fs.read_text(FILE)?.lines() {
        if line.is_empty() { continue }
        if tag.is_empty() || line.starts_with("[$tag] ") { out.push(line.clone()) }
    }
    out
}

pub fn list_notes(tag: str) -> str needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    let xs = entries(tag)?
    if xs.is_empty() { return "no notes yet\n" }
    let out = ""
    let n: u64 = 1
    for x in xs {
        out.push("$n. $x\n")
        n += 1
    }
    out
}
```

`let out: Vec<str> = []` creates an empty list; the annotation tells Blood the element type. `let out = ""` creates an owned, growable string, and `out.push(...)` appends to it. The counter `n` is mutable because every `let` is.

## Step 5: dispatch commands with custom errors

```blood
@derive(Copy, Eq, Show)
pub enum CliError { UnknownCommand, EmptyNote }

pub fn execute(a: Args) -> str needs { std.sys.Fs } fails { CliError, std.sys.IoError, std.Malformed } {
    match a.command {
        "add" => add_note(a.text, a.tag)?,
        "list" => list_notes(a.tag)?,
        "count" => "${entries(a.tag)?.len()} notes\n",
        _ => fail .UnknownCommand,
    }
}
```

Blood can match on strings, so the command name selects a branch directly. `match` must be exhaustive; `_` covers everything else. `CliError` is our own error type, an enum with two cases.

## Step 6: main, messages and exit codes

```blood
pub fn main() -> u8 needs { std.sys.Env, std.sys.Fs, std.sys.Stdio } {
    try {
        let a = cli.parse<Args>(std.os.args())?
        std.sys.Stdio.write_out(execute(a)?)?
        0
    } catch {
        CliError.UnknownCommand => {
            std.sys.Stdio.eprintln("logbook: unknown command, use add, list or count")
            2
        },
        CliError.EmptyNote => {
            std.sys.Stdio.eprintln("logbook: the note is empty")
            2
        },
        std.sys.IoError { .. } => 1,
        std.Malformed { .. } => 1,
        usage => cli.report(usage),
    }
}
```

`main` returns a `u8`, which becomes the exit code. `try { ... } catch { ... }` handles every error that can come out of the block:

- Our own errors print a helpful message on standard error and exit with 2.
- File errors exit with 1.
- Anything left, which here is a `cli` usage error, goes to `cli.report`.

When you match an enum error, name the variant, as in `CliError.UnknownCommand`. For struct errors such as `std.sys.IoError`, the pattern is `std.sys.IoError { .. }`.

## Step 7: test without touching the disk

Because file access is a declared service, tests can swap in an in-memory file system:

```blood
test "add then list" {
    provide { std.sys.MemFs } {
        assert execute(cli.parse<Args>(["add", "buy rum"])?)? == "added: buy rum\n"
        execute(cli.parse<Args>(["add", "fix sail", "--tag", "ship"])?)?
        assert execute(cli.parse<Args>(["list"])?)? == "1. buy rum\n2. [ship] fix sail\n"
        assert execute(cli.parse<Args>(["list", "-t", "ship"])?)? == "1. [ship] fix sail\n"
        assert execute(cli.parse<Args>(["count"])?)? == "2 notes\n"
    }
}

test "empty logbook" {
    provide { std.sys.MemFs } {
        assert execute(cli.parse<Args>(["list"])?)? == "no notes yet\n"
    }
}

test "errors" {
    provide { std.sys.MemFs } {
        let unknown: Option<str> = try execute(cli.parse<Args>(["burn"])?)
        assert unknown.is_none()
        let empty: Option<str> = try execute(cli.parse<Args>(["add"])?)
        assert empty.is_none()
    }
}
```

`cli.parse` takes a list of strings, so tests pass arguments directly instead of running the program. `try expr` turns a failure into a value; when a call can fail in more than one way, annotate the result as `Option<T>`, which records only whether it failed.

Run the tests:

```text
$ blood test
ok listed=0 picked=3 executed=3 passed=3 failed=0 skipped=0 refused=0
```

## Step 8: run it for real

```text
$ blood run -- add "buy rum"
added: buy rum
$ blood run -- add "fix sail" --tag ship
added: [ship] fix sail
$ blood run -- list
1. buy rum
2. [ship] fix sail
$ blood run -- count
2 notes
$ blood run -- burn
logbook: unknown command, use add, list or count
$ echo $?
2
```

To get a standalone binary, run `blood build`.

## Ideas to extend it

- Add a `done` command that rewrites a line with a check mark.
- Store notes as JSON with `@derive(std.Json)` so tags and dates are structured.
- Read notes from standard input with `std.sys.Stdio.read_in` when no text is given.
- Add a `--file` option so each project can keep its own logbook.

## The full source

```blood
// logbook: a tiny notes CLI. Tutorial code, unofficial, by The Drunk Kraken.
// Try: blood run -- add "buy rum" --tag ship
namespace logbook

pub const FILE: str = "logbook.txt"

@derive(cli.Command)
pub struct Args {
    @cli.Command(positional: true, help: "add, list or count")
    command: str,
    @cli.Command(positional: true, help: "Text of the note (for add)", default: "")
    text: str,
    @cli.Command(short: "t", help: "Tag for the note, or filter when listing", default: "")
    tag: str,
}

@derive(Copy, Eq, Show)
pub enum CliError { UnknownCommand, EmptyNote }

pub fn format_note(text: str, tag: str) -> str {
    if tag.is_empty() { text.clone() } else { "[$tag] $text" }
}

pub fn add_note(text: str, tag: str) -> str needs { std.sys.Fs } fails { CliError, std.sys.IoError, std.Malformed } {
    if text.trim().is_empty() { fail .EmptyNote }
    let old = if std.sys.Fs.exists(FILE)? { std.sys.Fs.read_text(FILE)? } else { "" }
    let line = format_note(text.trim(), tag)
    std.sys.write_text(FILE, "${old}${line}\n")?
    "added: $line\n"
}

pub fn entries(tag: str) -> Vec<str> needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    if !std.sys.Fs.exists(FILE)? { return [] }
    let out: Vec<str> = []
    for line in std.sys.Fs.read_text(FILE)?.lines() {
        if line.is_empty() { continue }
        if tag.is_empty() || line.starts_with("[$tag] ") { out.push(line.clone()) }
    }
    out
}

pub fn list_notes(tag: str) -> str needs { std.sys.Fs } fails { std.sys.IoError, std.Malformed } {
    let xs = entries(tag)?
    if xs.is_empty() { return "no notes yet\n" }
    let out = ""
    let n: u64 = 1
    for x in xs {
        out.push("$n. $x\n")
        n += 1
    }
    out
}

pub fn execute(a: Args) -> str needs { std.sys.Fs } fails { CliError, std.sys.IoError, std.Malformed } {
    match a.command {
        "add" => add_note(a.text, a.tag)?,
        "list" => list_notes(a.tag)?,
        "count" => "${entries(a.tag)?.len()} notes\n",
        _ => fail .UnknownCommand,
    }
}

pub fn main() -> u8 needs { std.sys.Env, std.sys.Fs, std.sys.Stdio } {
    try {
        let a = cli.parse<Args>(std.os.args())?
        std.sys.Stdio.write_out(execute(a)?)?
        0
    } catch {
        CliError.UnknownCommand => {
            std.sys.Stdio.eprintln("logbook: unknown command, use add, list or count")
            2
        },
        CliError.EmptyNote => {
            std.sys.Stdio.eprintln("logbook: the note is empty")
            2
        },
        std.sys.IoError { .. } => 1,
        std.Malformed { .. } => 1,
        usage => cli.report(usage),
    }
}

test "add then list" {
    provide { std.sys.MemFs } {
        assert execute(cli.parse<Args>(["add", "buy rum"])?)? == "added: buy rum\n"
        execute(cli.parse<Args>(["add", "fix sail", "--tag", "ship"])?)?
        assert execute(cli.parse<Args>(["list"])?)? == "1. buy rum\n2. [ship] fix sail\n"
        assert execute(cli.parse<Args>(["list", "-t", "ship"])?)? == "1. [ship] fix sail\n"
        assert execute(cli.parse<Args>(["count"])?)? == "2 notes\n"
    }
}

test "empty logbook" {
    provide { std.sys.MemFs } {
        assert execute(cli.parse<Args>(["list"])?)? == "no notes yet\n"
    }
}

test "errors" {
    provide { std.sys.MemFs } {
        let unknown: Option<str> = try execute(cli.parse<Args>(["burn"])?)
        assert unknown.is_none()
        let empty: Option<str> = try execute(cli.parse<Args>(["add"])?)
        assert empty.is_none()
    }
}
```

## Keep going

For a one-page set of Blood rules you can give your coding agent, grab the free **Blood AGENTS.md Lite**: [download it free](https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

If you would rather start from finished projects, **Blood Starter Templates** (USD 12) has six tested projects, including a CLI with typed flags and a file-processing tool: [Blood Starter Templates](https://whop.com/checkout/plan_LVd5EaOacVzd5?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene). The **Blood Everything Bundle** (USD 29) includes the templates plus the cookbook, the AI Context Pack and the guides for Rust, Go and TypeScript developers: [Blood Everything Bundle](https://whop.com/checkout/plan_gHnxlBqbMUIr8?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene).

---

*Unofficial. Not affiliated with Anomaly or the Blood team. Targets Blood v0.0.26, which is pre-alpha. Disclosure: The Drunk Kraken sells unofficial Blood learning material.*
