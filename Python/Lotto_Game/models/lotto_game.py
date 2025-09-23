# models/lotto_game.py

import random
from utils.ValidationHelper import ValidationHelper

MIN_NUM = 1
MAX_NUM = 45
PICK_COUNT = 6

class LottoGame:

    # Return 6 random unique numbers
    def system_numbers(self):

        numbers = random.sample(range(MIN_NUM, MAX_NUM + 1), PICK_COUNT)
        numbers.sort()
        return numbers


    """
    # Compare user numbers with a new draw
    def compare(self, user_numbers):

        ok, msg = self.validate_user_numbers(user_numbers)
        if not ok:
            raise ValueError(msg)

        drawn_numbers = self.system_numbers()
        matches = set(user_numbers).intersection(drawn_numbers) #intersection finde Common (moshtarak) numbers
        return len(matches), list(matches), drawn_numbers
        """


    #"""
    #Compare user numbers with drawn numbers, position-sensitive
    def compare(self, user_numbers):
        ok, msg = self.validate_user_numbers(user_numbers)
        if not ok:
            raise ValueError(msg)

        drawn_numbers = self.system_numbers()
        matches = []

        # count exact matches  have to same index, same value
        for i in range(len(user_numbers)):
            if user_numbers[i] == drawn_numbers[i]:
                matches.append(user_numbers[i])

        count = len(matches)
        return count, matches, drawn_numbers

        #"""


    #Validate user numbers with ValidationHelper
    def validate_user_numbers(self, user_numbers):

        if user_numbers is None or len(user_numbers) != PICK_COUNT:
            return False, "Need exactly 6 numbers."

        if len(set(user_numbers)) != PICK_COUNT:
            return False, "Numbers must be unique."

        for n in user_numbers:
            if not ValidationHelper.is_numeric(str(n)):
                return False, "All numbers must be digits."
            if not ValidationHelper.is_in_range(n, MIN_NUM, MAX_NUM):
                return False, f"Numbers must be between {MIN_NUM} and {MAX_NUM}."

        return True, "OK"