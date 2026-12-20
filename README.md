# Players vs. Reviews

[![Build status][Build image]][Build]
[![Code coverage][Codecov image]][Codecov]

  [Build]: <https://github.com/woctezuma/players-vs-reviews/actions>
  [Build image]: <https://github.com/woctezuma/players-vs-reviews/workflows/Python package/badge.svg?branch=master>

  [Codecov]: https://codecov.io/gh/woctezuma/players-vs-reviews
  [Codecov image]: https://codecov.io/gh/woctezuma/players-vs-reviews/branch/master/graph/badge.svg

This repository contains code to compute a ranking of Steam games with unusual ratio players vs. reviews.

## Installation

```bash
pip install -r requirements.txt
```

Or, with the package metadata:

```bash
pip install .
```

## Usage

After installation:

```bash
players-vs-reviews
```

Or, directly from the repository:

```bash
python compute_ratio_players_vs_reviews.py
```

This fetches SteamSpy data and prints the top 25 games ranked by the players-to-reviews ratio (using `--ratio-exponent -1`, i.e. games with many reviews relative to owners appear first).

### Parameters

The ranking can be tuned via command-line options:

| Option | Default | Description |
|---|---|---|
| `--ratio-exponent` | `-1` | Exponent applied to the players/reviews ratio. `-1` ranks games with high review-to-player ratio first. |
| `--player-str` | `owners` | SteamSpy key for player count: `owners` or `players_forever`. |
| `--num-top-games-to-print` | `25` | Positive number of games to display. |
| `--output-filename` | `None` | If set, write the ranking to this file instead of stdout. |
| `--output-format` | `markdown` | Output format: `markdown`, `csv`, or `json`. |
| `--cache-filename` | SteamSpy cache | Read/write SteamSpy data at this cache file. |
| `--quiet` | `false` | Do not print SteamSpy metadata after a Markdown ranking. |

For example:

```bash
players-vs-reviews \
  --ratio-exponent -1 \
  --player-str owners \
  --num-top-games-to-print 10 \
  --output-filename ranking.md
```

### Output formats

Markdown is the default and includes a link to each Steam store page. Metadata follows the ranking unless `--quiet` is set.

CSV and JSON outputs contain `rank`, `appid`, `name`, and `url` fields. Metadata is always suppressed for these formats so stdout remains valid structured output.

```bash
players-vs-reviews --output-format csv --output-filename ranking.csv
players-vs-reviews --output-format json --num-top-games-to-print 10
```

### Caching and errors

`steamspypi` automatically caches downloaded data. Use `--cache-filename` to choose a different cache file; remove that file to force a fresh download. Data-loading failures and empty responses produce a concise error and exit with status 1.

Run `players-vs-reviews --help` to see all options.

## Testing

```bash
pip install pytest pytest-cov
pytest tests.py -v
```

## Reference ##

* [a ResetERA post](https://www.resetera.com/posts/6011450/) showing the results.
