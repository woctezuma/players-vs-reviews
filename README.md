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

This fetches SteamSpy data and prints the top 25 games ranked by the players-to-reviews ratio (using `ratio_exponent = -1`, i.e. games with many reviews relative to owners appear first).

### Parameters

The ranking can be tuned via `main()` in `compute_ratio_players_vs_reviews.py`:

| Parameter | Default | Description |
|---|---|---|
| `ratio_exponent` | `-1` | Exponent applied to the players/reviews ratio. `-1` ranks games with high review-to-player ratio first. |
| `player_str` | `'owners'` | SteamSpy key for player count: `'owners'` or `'players_forever'`. |
| `num_top_games_to_print` | `25` | Number of games to display. |
| `output_filename` | `None` | If set, write the ranking to this file instead of stdout. |

## Testing

```bash
pip install pytest pytest-cov
pytest tests.py -v
```

## Reference ##

* [a ResetERA post](https://www.resetera.com/posts/6011450/) showing the results.
