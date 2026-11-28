from business.elo import (
    K_FACTOR,
    START_RATING,
    rating_change,
    win_probability,
)


def test_constants():
    assert START_RATING == 1200
    assert K_FACTOR == 32


def test_win_probability_equal_ratings_is_half():
    assert win_probability(1200, 1200) == 0.5


def test_equal_ratings_change_16():
    assert rating_change(1200, 1200) == 16


def test_underdog_wins_24():
    assert rating_change(1200, 1400) == 24


def test_favourite_wins_8():
    assert rating_change(1400, 1200) == 8
