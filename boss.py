
import random
from collections import Counter
from game_utils import Enemy
from art import ENEMY_ART


class FinalBoss(Enemy):
    """
    Final Boss that learns from the player's previous moves.
    """

    def __init__(self):
        super().__init__(
            name="Python Pete",
            health=60,
            min_damage=2,
            max_damage=6,
            art=ENEMY_ART["Python Pete"],
            is_boss=True
        )

    def rps_choice(self, player=None):
        """
        Choose a move that counters the player's most
        frequently used Rock, Paper, or Scissors move.
        """

        # If there is no player history, choose randomly.
        if player is None or not player.rps_history:
            return random.randint(1, 3)

        # Count the player's previous moves.
        move_counts = Counter(player.rps_history)

        # Find the highest number of occurrences.
        highest_count = max(move_counts.values())

        # Find all moves tied for the highest count.
        most_used_moves = [
            move for move, count in move_counts.items()
            if count == highest_count
        ]

        # Randomly choose one of the most-used moves.
        predicted_move = random.choice(most_used_moves)

        # Choose the move that beats the player's predicted move.
        counter_moves = {
            1: 2,
            2: 3,
            3: 1
        }

        return counter_moves[predicted_move]


def create_boss() -> FinalBoss:
    """
    Create and return the Final Boss.
    """
    return FinalBoss()
