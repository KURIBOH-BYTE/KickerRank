START_RATING = 1200
K_FACTOR = 32


def win_probability(rating_a, rating_b):
    # Elo formula: probability that A beats B (0 to 1).
    # A difference of 400 points means the stronger player wins 10 times as often.
    probability = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    return probability


def rating_change(rating_winner, rating_loser):
    # The more unexpected the win (low probability), the more points.
    # K_FACTOR is the maximum number of points per game.
    expected = win_probability(rating_winner, rating_loser)
    change = round(K_FACTOR * (1 - expected))
    return change
