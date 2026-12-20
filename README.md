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
| `--num-top-games-to-print` | `25` | Number of games to display. |
| `--output-filename` | `None` | If set, write the ranking to this file instead of stdout. |

For example:

```bash
python compute_ratio_players_vs_reviews.py \
  --ratio-exponent -1 \
  --player-str owners \
  --num-top-games-to-print 10 \
  --output-filename ranking.md
```

Run `python compute_ratio_players_vs_reviews.py --help` to see all options.

## Testing

```bash
pip install pytest pytest-cov
pytest tests.py -v
```

## Reference ##

* [a ResetERA post](https://www.resetera.com/posts/6011450/) showing the results.
