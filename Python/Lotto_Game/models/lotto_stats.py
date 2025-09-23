


class LottoStats:
    # Initialize counters for 0 up to 6 matches, all start at 0.
    def __init__(self):
        self.stats = {
            0: 0,
            1: 0,
            2: 0,
            3: 0,
            4: 0,
            5: 0,
            6: 0
        }

    # Add +1 to the counter of given matches 0 up to 6
    def update(self, matches):
        if 0 <= matches <= 6:
            self.stats[matches] = self.stats[matches] + 1
        else:
            #  If number is outside 0 up to 6 not valid
            raise ValueError("Matches must be between 0 and 6")

    #  Set all counters back to 0
    def reset(self):
        self.stats[0] = 0
        self.stats[1] = 0
        self.stats[2] = 0
        self.stats[3] = 0
        self.stats[4] = 0
        self.stats[5] = 0
        self.stats[6] = 0

    # Return the current statistics dictionary
    def get_statistics(self):
        return self.stats