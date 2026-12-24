"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit: int = 20):
        self.limit = limit

    def _reached_the_limit(self, game):
        return game.turn_total >= self.limit

    def _holding_wins(self, game):
        return game.scores[game.player] + game.turn_total >= game.goal

    def _one_short_of_winning(self, game):
        return game.scores[game.player] + game.turn_total == game.goal - 1

    def wants_to_roll(self, game):
        # Rolls if holding doesn't win and (limit is not reached or is one short of winning)
        return not self._holding_wins(game) and (
            not self._reached_the_limit(game) or self._one_short_of_winning(game)
        )


def play_turn(game, strategy):
    values = []

    while strategy.wants_to_roll(game):
        values.append(game.roll())
        if values[-1] == 1:
            return values

    game.hold()
    return values
