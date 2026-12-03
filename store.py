# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from game_utils import Player
from text import (
    STORE_MESSAGE,
    VALID_STORE_CHOICES,
    STORE_REPEAT_MESSAGE,
)
from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS,
    POTION_PRICE,
    REVIVAL_FEATHER_PRICE,
    MAX_POTIONS,
)

def shop(player: Player):
    """
    Allow the player to visit the store and purchase items.

    The function should:
    1. Display the store menu and ask what the player wants to buy.
    2. Continue asking until a valid choice is entered.
       Invalid choices must not change the player's gold,
       inventory, health, or damage.
    3. Process the selected purchase or leave action.
    4. Repeat the menu until the player chooses to leave the store.

    The store contains the following items:

    Choice "1": Weighted Rock
        - Costs ROCK_PRICE gold.
        - Can only be purchased once.
        - Set player.has_weighted_rock to True.
        - Increase minimum damage by ROCK_MIN_DAMAGE_BONUS.

    Choice "2": Paper Armor
        - Costs PAPER_PRICE gold.
        - Can only be purchased once.
        - Set player.has_paper_armor to True.
        - Increase maximum health by PAPER_MAX_HEALTH_BONUS.
        - Leave current health unchanged.

    Choice "3": Sharpened Scissors
        - Costs SCISSORS_PRICE gold.
        - Can only be purchased once.
        - Set player.has_sharpened_scissors to True.
        - Increase maximum damage by SCISSORS_MAX_DAMAGE_BONUS.

    Choice "4": Health Potion
        - Costs POTION_PRICE gold.
        - Can be purchased multiple times up to MAX_POTIONS.
        - Increase player.potions by one.
        - Leave current health unchanged upon purchase.
        - Restores POTION_HEAL_AMOUNT health when used.
        - Cannot be purchased if the potion limit is reached.

    Choice "5": Revival Feather
        - Costs REVIVAL_FEATHER_PRICE gold.
        - The player can only carry one at a time.
        - Set player.has_revival_feather to True.
        - Revives a defeated player with half of their maximum
          health, rounded down, with a minimum of 1 health.
        - The feather is consumed upon successful revival.
        - Cannot be purchased if the player already owns one.

    For each purchase attempt:
        - Check whether the player already owns the item or
          has reached its inventory limit first.
        - If already owned or the inventory limit is reached,
          display an appropriate message.
        - Otherwise, check whether the player has at least the price.
          A player with exactly the required gold can buy the item.
        - If affordable, subtract the price exactly once and apply
          the item's ownership flag, inventory update, or bonus,
          when applicable.
        - Display a message confirming a successful purchase.
        - If unaffordable, display an insufficient-gold message.
        - Rejected purchases must leave all player attributes unchanged.

    Choice "6": Leave
        - Display a departure message.
        - Leave all player attributes unchanged.
        - Exit the store and return to the main game.

    Pause for Enter after each purchase attempt while the player
    remains in the store, including unsuccessful attempts.
    Do not pause when leaving the store.

    The Crown of the Three Hands is no longer available for
    purchase. It is awarded upon defeating the final dungeon boss.

    Args:
        player: The Player object representing the current player.
    """

    # Keep displaying the store until the player chooses to leave.
    still_shopping = True

    while still_shopping:

        # Ask the player what they would like to buy.
        player_store_choice = input(STORE_MESSAGE)

        # Validate the player's choice.
        while player_store_choice not in VALID_STORE_CHOICES:
            player_store_choice = input(STORE_REPEAT_MESSAGE)

        # ----------------------------------------------------
        # CHOICE 1: WEIGHTED ROCK
        # ----------------------------------------------------
        if player_store_choice == "1":

            # First, check whether the player already owns it.
            if player.has_weighted_rock:
                print("You already own a Weighted Rock!")

            # Otherwise, check whether the player can afford it.
            elif player.money >= ROCK_PRICE:

                # Subtract the price from the player's money.
                # HINT: Look at the Player methods in game_utils.py.
                player.pay_gold(ROCK_PRICE)

                # Mark the item as owned.
                player.has_weighted_rock = True

                # Apply the minimum-damage bonus.
                # HINT: Look at the Player methods in game_utils.py.
                player.update_min_dmg(ROCK_MIN_DAMAGE_BONUS)

                print("You bought a Weighted Rock!")
                print(
                    f"Your minimum damage has increased to "
                    f"{player.min_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 2: PAPER ARMOR
        # ----------------------------------------------------
        elif player_store_choice == "2":

            if player.has_paper_armor:
                print("You already own Paper Armor!")

            elif player.money >= PAPER_PRICE:

                # Pay for the item.
                player.pay_gold(PAPER_PRICE)

                # Mark the item as owned.
                player.has_paper_armor = True

                # Apply the maximum-health bonus.
                player.update_max_health(PAPER_MAX_HEALTH_BONUS)

                print("You bought Paper Armor!")
                print(
                    f"Your max health has increased to "
                    f"{player.max_health}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 3: SHARPENED SCISSORS
        # ----------------------------------------------------
        elif player_store_choice == "3":

            if player.has_sharpened_scissors:
                print("You already own Sharpened Scissors!")

            elif player.money >= SCISSORS_PRICE:

                # Pay for the item.
                player.pay_gold(SCISSORS_PRICE)

                # Mark the item as owned.
                player.has_sharpened_scissors = True

                # Apply the maximum-damage bonus.
                player.update_max_dmg(SCISSORS_MAX_DAMAGE_BONUS)

                print("You bought Sharpened Scissors!")
                print(
                    f"Your maximum damage has increased to "
                    f"{player.max_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 4: HEALTH POTION
        # ----------------------------------------------------
        elif player_store_choice == "4":

            # Check whether the player has reached the potion limit.
            if player.potions >= MAX_POTIONS:
                print("You cannot carry" \
                " any more potions.")

            # Otherwise, check whether the player can afford it.
            elif player.money >= POTION_PRICE:

                # Pay for the health potion.
                player.pay_gold(POTION_PRICE)

                # Add one potion to the player's inventory.
                player.potions += 1

                print("You purchased a Health Potion!")

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 5: REVIVAL FEATHER
        # ----------------------------------------------------
        elif player_store_choice == "5":

            # Check whether the player already owns a revival feather.
            if player.has_revival_feather:
                print("You already own a Revival Feather.")

            # Otherwise, check whether the player can afford it.
            elif player.money >= REVIVAL_FEATHER_PRICE:

                # Pay for the revival feather.
                player.pay_gold(REVIVAL_FEATHER_PRICE)

                # Add the revival feather to the player's inventory.
                player.has_revival_feather = True

                print("You purchased a Revival Feather!")

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 6: LEAVE
        # ----------------------------------------------------
        elif player_store_choice == "6":
            print("You leave the shop.")
            still_shopping = False

        # Pause only if the player is staying in the store.
        if still_shopping:
            input("Press Enter to continue...")