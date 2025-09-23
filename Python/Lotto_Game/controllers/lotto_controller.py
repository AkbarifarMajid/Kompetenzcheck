
#  controller to connect LottoGame and LottoStats

from models.lotto_game import LottoGame
from models.lotto_stats import LottoStats

class LottoController:
    # Create one game and one stats object
    def __init__(self):
        self.game = LottoGame()
        self.stats = LottoStats()

    # Play one round and compare user numbers with draw(ghore)
    def play_once_controller(self, user_numbers):
        count, matches, drawn = self.game.compare(user_numbers)
        self.stats.update(count)  # update statistics
        return count, matches, drawn

    def get_stats_controller(self):
        # Return current(jari) statistics(argham)
        return self.stats.get_statistics()

    #Reset all statistics to 0
    def reset_stats_controller(self):
        self.stats.reset()


    #play several rounds in a loop
    def play_many_sync_controller(self, user_numbers, rounds):
        for i in range(rounds):
            self.play_once_controller(user_numbers)