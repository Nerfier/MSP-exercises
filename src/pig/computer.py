"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit: int = 20):
        self.limit = limit

    def wants_to_roll(self, game):
        return (
            game.turn_total < self.limit
            or game.scores[game.player] + game.turn_total == game.goal - 1
        ) and not (game.scores[game.player] + game.turn_total >= game.goal)
