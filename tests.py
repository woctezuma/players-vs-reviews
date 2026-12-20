import io
import unittest
from unittest.mock import patch

import compute_ratio_players_vs_reviews as mod


def make_game(
    owners=1000,
    owners_variance=100,
    positive=50,
    negative=10,
    name='Test Game',
    appid='12345',
):
    return {
        'appid': appid,
        'name': name,
        'owners': owners,
        'owners_variance': owners_variance,
        'positive': positive,
        'negative': negative,
    }


class TestGetMidOfInterval(unittest.TestCase):
    def test_simple_interval(self):
        self.assertEqual(mod.get_mid_of_interval('1000..2000'), 1500.0)

    def test_interval_with_commas(self):
        self.assertEqual(mod.get_mid_of_interval('1,000..2,000'), 1500.0)

    def test_single_value_interval(self):
        self.assertEqual(mod.get_mid_of_interval('500..500'), 500.0)

    def test_decimal_bounds(self):
        self.assertEqual(mod.get_mid_of_interval('100.5..200.5'), 150.5)


class TestComputeRatioPlayersVsReviews(unittest.TestCase):
    def test_normal_ratio(self):
        game = make_game(owners=1000, positive=50, negative=10)
        ratio = mod.compute_ratio_players_vs_reviews(game)
        self.assertAlmostEqual(ratio, 1000 / 60)

    def test_ratio_exponent(self):
        game = make_game(owners=1000, positive=50, negative=10)
        ratio = mod.compute_ratio_players_vs_reviews(game, ratio_exponent=2)
        self.assertAlmostEqual(ratio, (1000 / 60) ** 2)

    def test_zero_reviews_returns_minus_one(self):
        game = make_game(owners=1000, positive=0, negative=0)
        ratio = mod.compute_ratio_players_vs_reviews(game)
        self.assertEqual(ratio, -1)

    def test_fewer_players_than_reviews_returns_minus_one(self):
        game = make_game(owners=30, positive=50, negative=10)
        ratio = mod.compute_ratio_players_vs_reviews(game)
        self.assertEqual(ratio, -1)

    def test_noise_exceeds_signal_returns_minus_one(self):
        game = make_game(owners=100, owners_variance=200, positive=10, negative=5)
        ratio = mod.compute_ratio_players_vs_reviews(game)
        self.assertEqual(ratio, -1)

    def test_owners_as_string_interval(self):
        game = make_game(owners='10,000..20,000', positive=100, negative=50)
        del game['owners_variance']
        ratio = mod.compute_ratio_players_vs_reviews(game)
        self.assertAlmostEqual(ratio, 15000 / 150)

    def test_players_forever_key(self):
        game = make_game()
        game['players_forever'] = 5000
        game['players_forever_variance'] = 500
        ratio = mod.compute_ratio_players_vs_reviews(game, player_str='players_forever')
        self.assertAlmostEqual(ratio, 5000 / 60)

    def test_players_forever_missing_returns_minus_one(self):
        game = make_game()
        ratio = mod.compute_ratio_players_vs_reviews(game, player_str='players_forever')
        self.assertEqual(ratio, -1)


class TestRankGamesBasedOnRatio(unittest.TestCase):
    def test_ranking_order(self):
        data = {
            '1': make_game(appid='1', name='Low Ratio', owners=100, positive=50, negative=40),
            '2': make_game(appid='2', name='High Ratio', owners=10000, positive=10, negative=5),
            '3': make_game(appid='3', name='Zero Reviews', owners=1000, positive=0, negative=0),
        }
        ranking = mod.rank_games_based_on_ratio_players_vs_reviews(data)
        self.assertEqual(ranking[0][1], 'High Ratio')
        self.assertEqual(ranking[-1][1], 'Zero Reviews')

    def test_ranking_with_exponent(self):
        data = {
            '1': make_game(appid='1', name='Game A', owners=200, positive=10, negative=10),
            '2': make_game(appid='2', name='Game B', owners=400, positive=10, negative=10),
        }
        ranking = mod.rank_games_based_on_ratio_players_vs_reviews(data, ratio_exponent=-1)
        self.assertEqual(ranking[0][1], 'Game A')


class TestPrintRankingToFileStream(unittest.TestCase):
    def test_print_to_stdout(self):
        ranking = [('12345', 'Test Game')]
        buf = io.StringIO()
        with patch('sys.stdout', buf):
            mod.print_ranking_to_file_stream(ranking)
        output = buf.getvalue()
        self.assertIn('Test Game', output)
        self.assertIn('12345', output)

    def test_print_to_file_stream(self):
        ranking = [('12345', 'Test Game')]
        buf = io.StringIO()
        mod.print_ranking_to_file_stream(ranking, outfile=buf)
        output = buf.getvalue()
        self.assertIn('Test Game', output)

    def test_num_top_games_limit(self):
        ranking = [('1', 'Game A'), ('2', 'Game B'), ('3', 'Game C')]
        buf = io.StringIO()
        mod.print_ranking_to_file_stream(ranking, outfile=buf, num_top_games_to_print=2)
        output = buf.getvalue()
        self.assertIn('Game A', output)
        self.assertIn('Game B', output)
        self.assertNotIn('Game C', output)

    def test_empty_ranking(self):
        buf = io.StringIO()
        mod.print_ranking_to_file_stream([], outfile=buf)
        self.assertEqual(buf.getvalue(), '')

    def test_rank_width_matches_number_of_games(self):
        for num_games, expected_first_rank in ((1, '1.'), (10, '01.'), (100, '001.')):
            with self.subTest(num_games=num_games):
                ranking = [
                    (str(appid), f'Game {appid}')
                    for appid in range(1, num_games + 1)
                ]
                buf = io.StringIO()
                mod.print_ranking_to_file_stream(ranking, outfile=buf)
                lines = buf.getvalue().splitlines()
                self.assertTrue(lines[0].startswith(expected_first_rank + '\t'))
                self.assertTrue(lines[-1].startswith(f'{num_games}.\t'))


class TestMain(unittest.TestCase):
    @patch('steamspypi.load')
    def test_main_with_mock_data(self, mock_load):
        mock_load.return_value = {
            '1': make_game(appid='1', name='Mock Game', owners=10000, positive=10, negative=5),
        }
        self.assertTrue(mod.main([]))

    @patch('steamspypi.load')
    @patch('compute_ratio_players_vs_reviews.print_ranking_to_file')
    @patch('compute_ratio_players_vs_reviews.rank_games_based_on_ratio_players_vs_reviews')
    def test_main_with_cli_arguments(self, mock_rank, mock_print, mock_load):
        data = {
            '1': make_game(appid='1', name='Mock Game', owners=10000, positive=10, negative=5),
        }
        mock_load.return_value = data
        mock_rank.return_value = []

        self.assertTrue(mod.main([
            '--ratio-exponent', '2.5',
            '--player-str', 'players_forever',
            '--num-top-games-to-print', '5',
            '--output-filename', 'ranking.md',
        ]))

        mock_rank.assert_called_once_with(data, 2.5, 'players_forever')
        mock_print.assert_called_once_with([], 'ranking.md', 5)


if __name__ == '__main__':
    unittest.main()
