# ============================================================
# DUNGEON CRAWL
#
# The dungeon replaces the old single battle.
#
# The player starts on floor 1 and meets one enemy per floor.
# After winning a fight, the player chooses to delve deeper or
# return to town. The trip ends when the player:
#   - returns to town,
#   - runs from a fight,
#   - clears the last floor, or
#   - dies (the fight ends the game).
#
# Health is NOT restored between floors, so going deeper is a risk.
# Every trip into the dungeon starts again at floor 1.
# ============================================================
from game_utils import Player, Enemy
from battle_ground import fight
from constants import DUNGEON_FLOORS
from narrator import narrate
from text import (
    DUNGEON_ENTER_MESSAGE,
    DUNGEON_FLOOR_MESSAGE,
    DUNGEON_CHOICE_MESSAGE,
    VALID_DUNGEON_CHOICES,
    DUNGEON_REPEAT_MESSAGE,
    DUNGEON_RETURN_MESSAGE,
    DUNGEON_CLEARED_MESSAGE,
)


def create_enemy(floor: int) -> Enemy:
    """
    Create the enemy the player meets on a floor.

    PLACEHOLDER: every floor has the same kind of enemy, which gets
    stronger on deeper floors. This will be replaced by the real
    enemy roster (enemies.py) and the final boss (boss.py).

    Args:
        floor: The floor number, starting at 1.

    Returns:
        The Enemy object for that floor.
    """

    # The last floor belongs to the final boss.
    if floor == DUNGEON_FLOORS:
        return Enemy(
            name="Final Boss",
            health=20,
            min_damage=2,
            max_damage=6,
            is_boss=True
        )

    # Deeper floors have tougher enemies.
    return Enemy(
        name="Dungeon Dweller",
        health=4 + (2 * floor),
        min_damage=1,
        max_damage=2 + floor
    )


def delve_or_return(player: Player, floor: int) -> str:
    """
    Ask the player whether to go down to the next floor or return to town.

    Args:
        player: The Player object representing the current player.
        floor: The floor the player just cleared.

    Returns:
        "1" if the player delves deeper.
        "2" if the player returns to town.
    """

    # Fill in the placeholders in the message.
    choice_message = DUNGEON_CHOICE_MESSAGE
    choice_message = choice_message.replace("~NEXTFLOOR~", str(floor + 1))
    choice_message = choice_message.replace("~HEALTH~", str(player.health))

    choice = input(choice_message)

    # Validate the player's choice.
    while choice not in VALID_DUNGEON_CHOICES:
        choice = input(DUNGEON_REPEAT_MESSAGE)

    return choice


def explore_dungeon(player: Player):
    """
    Run one trip into the dungeon, starting at floor 1.

    On each floor the function should:
    1. Display the floor number and narrate the player's arrival.
    2. Create that floor's enemy.
    3. Run the fight.
    4. If the player ran, end the trip.
    5. If that was the last floor, end the trip.
    6. Otherwise ask the player to delve deeper or return to town.

    Args:
        player: The Player object representing the current player.
    """

    print(DUNGEON_ENTER_MESSAGE)

    floor = 1

    while floor <= DUNGEON_FLOORS:

        # Display which floor the player is on.
        floor_message = DUNGEON_FLOOR_MESSAGE
        floor_message = floor_message.replace("~FLOOR~", str(floor))
        floor_message = floor_message.replace("~TOTAL~", str(DUNGEON_FLOORS))
        print(floor_message)

        # Narrate the arrival. Floor 1 is the entrance to the dungeon,
        # so it gets the "entering the dungeon" narration instead.
        if floor == 1:
            print(narrate("enter_dungeon", player=player, floor=floor))
        else:
            print(narrate("enter_floor", player=player, floor=floor))
        print()

        # Each floor has exactly one encounter.
        enemy = create_enemy(floor)
        result = fight(player, enemy, floor)

        # Running from a fight sends the player back to town.
        # (If the player dies, fight() ends the game and never returns.)
        if result == "fled":
            return

        # Winning on the last floor means the dungeon is cleared.
        # TODO: award the Crown of the Three Hands here once the
        # final boss is in place.
        if floor == DUNGEON_FLOORS:
            print(DUNGEON_CLEARED_MESSAGE.replace("~PLAYERNAME~", player.name))
            input("Press Enter to continue...")
            return

        # Otherwise the player chooses what to do next.
        choice = delve_or_return(player, floor)

        # Choice "2" means return to town.
        if choice == "2":
            print(narrate("return_to_town", player=player, floor=floor))
            print(DUNGEON_RETURN_MESSAGE.replace("~PLAYERNAME~", player.name))
            input("Press Enter to continue...")
            return

        # Choice "1" means go down one floor.
        floor += 1
