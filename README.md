# Blood by Example (unofficial)

Static site: https://drunk-kraken.github.io/blood-by-example/

**Guides:** [Blood Harbor Guides](https://drunk-kraken.github.io/blood-harbor/guides/), including [Blood hello world, explained line by line](https://drunk-kraken.github.io/blood-harbor/guides/blood-hello-world/) and the [Blood cheatsheet](https://drunk-kraken.github.io/blood-harbor/guides/blood-cheatsheet/).

Unofficial. Not affiliated with Anomaly or the Blood team. By The Drunk Kraken.

## Build

The site is plain HTML generated from Markdown by `build.py` (Python 3, no dependencies):

```sh
python3 build.py _site
```

- `content/examples/`: 37 tested example pages plus `index.md`
- `content/tutorials/`: 5 tutorials
- `assets/`: stylesheet and favicon

The generated HTML is committed at the repository root and served by GitHub Pages from `main`.
