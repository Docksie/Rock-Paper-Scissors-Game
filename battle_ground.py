# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
import sys
import random

from game_utils import Player, Enemy
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
    RPS_POTION_MESSAGE,
    POTION_CHOICE,
    RPS_POTION_REPEAT_MESSAGE,
)
from constants import RPS_MAP
from enemies import award_loot
from items import use_potion, use_revival_feather
from narrator import narrate


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """
    Check whether the battle has ended.

    The battle is over when either:
    - the enemy's health is 0 or less
    - the player's health is 0 or less

    Returns:
        A tuple containing:
        - a Boolean indicating whether the fight is over
        - a string identifying the winner

        The winner should be:
        - "player" if the enemy has been defeated
        - "enemy" if the player has been defeated
        - an empty string if the battle is still continuing
    """

    # Start by assuming the fight is still going.
    fights_over = False
    winner = ""

    # If the enemy has no health left,
    # the player won.
    # HINT: look at what attributes the enemy has
    if enemy.health < 1:
        fights_over = True
        winner = "player"

    # Otherwise, if the player has no health left,
    # the enemy won.
    # HINT: look at what attributes the player has
    elif player.health < 1:
        fights_over = True
        winner = "enemy"

    # Return BOTH values as a tuple.
    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """
    Ask the player whether they want to fight or run.

    The function should:
    1. Display the fight-or-run message.
    2. Include the enemy's name in the message.
    3. Include the player's current health in the message.
    4. Ask the player to choose whether to fight or run.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        The player's validated fight-or-run choice as a string.
    """

    # Start with the provided fight message.
    fight_message = FIGHT_RUN_MESSAGE

    # Replace the placeholders in the message.
    #
    # HINT: look at the fight_run_message
    # Replace ~ENEMYNAME~ with the enemy's name.
    # Replace ~HEALTH~ with the player's current health as a string.
    # my_string.replace("old text", "new text")
    fight_message = fight_message.replace("~ENEMYNAME~", enemy.name)
    fight_message = fight_message.replace("~HEALTH~", str(player.health))

    # Ask the player whether they want to fight or run.
    fight_run_choice = input(fight_message)

    # Validate the player's choice.
    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE)

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """
    Determine the winner of one Rock-Paper-Scissors round.

    The choices use the following values:
    - 1 = Rock
    - 2 = Paper
    - 3 = Scissors

    The function should:
    1. Display the player's choice.
    2. Display the enemy's choice.
    3. Determine whether the player wins, loses, or draws.
    4. Display an appropriate message describing the result.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
        note we are returning integers not strings.
    """

    # RPS_MAP converts the numbers 1, 2, and 3
    # into the words Rock, Paper, and Scissors.
    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    # If both choices are the same, it is a draw.
    if player_rps_choice == enemy_rps_choice:
        print(f"You both chose {player_choice_text}")
        return 3

    # Otherwise, check all three ways the player can win.
    elif (
        # Rock beats Scissors
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or
        # Paper beats Rock
        (player_rps_choice == 2 and enemy_rps_choice == 1)
        or
        # Scissors beat Paper
        (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}"
        )
        return 1

    # If it was not a draw and the player did not win,
    # the enemy must have won.
    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy
):
    """
    Apply damage based on the result of a Rock-Paper-Scissors round.

    If the player wins:
    - Generate a random amount of damage between the player's
      minimum and maximum damage.
    - Apply that damage to the enemy.
    - Display the amount of damage dealt.

    If the enemy wins:
    - Generate a random amount of damage between the enemy's
      minimum and maximum damage.
    - Apply that damage to the player.
    - Display the amount of damage taken.

    If the round is a draw:
    - No damage should be dealt.

    Args:
        rps_outcome: The result of the Rock-Paper-Scissors round.
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.
    """

    # Outcome 1 means the player won the RPS round.
    # HINT: rps_outcome is an integer: 1 = player wins, 2 = enemy wins, 3 = draw.
    if rps_outcome == 1:

        # Generate damage using the player's damage range.
        dmg_amount = random.randint(
            player.min_damage,
            player.max_damage
        )

        # Some enemies resist or are weak to certain throws.
        # The player's most recent throw is the last item in rps_history.
        if player.rps_history:
            player_throw = player.rps_history[-1]
            multiplier = enemy.damage_multiplier(player_throw)

            if multiplier < 1:
                print(f"{enemy.name} resists {RPS_MAP[player_throw]}!")
            elif multiplier > 1:
                print(f"{enemy.name} is weak to {RPS_MAP[player_throw]}!")

            # int() drops any fraction, so half of 9 damage is 4.
            # max() makes sure a winning throw always deals at least
            # 1 damage, even when a resisted hit would round down to 0.
            dmg_amount = max(1, int(dmg_amount * multiplier))

        print(f"You deal {dmg_amount} damage to the enemy!")

        # Apply damage to the enemy.
        # HINT: Look at the Enemy methods in game_utils.py.
        enemy.take_damage(dmg_amount)

    # Outcome 2 means the enemy won the RPS round.
    elif rps_outcome == 2:

        # Generate damage using the enemy's damage range.
        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        print(f"You take {dmg_amount} damage!")

        # Apply damage to the player.
        player.take_damage(dmg_amount)

    # Outcome 3 is a draw, so no damage occurs.
    elif rps_outcome == 3:
        print("No damage taken this round.")


def choose_throw(player: Player) -> int:
    """
    Ask the player for their throw, letting them drink potions first.

    A player who is carrying potions gets a fourth choice: drink a
    Health Potion. Drinking does not use up the round, so afterward
    the player is asked again. The enemy does not get a free hit.

    A player with no potions sees the normal three choices.

    Args:
        player: The Player object representing the current player.

    Returns:
        The player's throw as an integer:
        1 = Rock, 2 = Paper, 3 = Scissors.
    """

    # Keep asking until the player picks Rock, Paper, or Scissors.
    while True:

        if player.potions > 0:
            # Show the menu that includes the potion choice.
            message = RPS_POTION_MESSAGE
            message = message.replace("~HEALTH~", str(player.health))
            message = message.replace("~MAXHEALTH~", str(player.max_health))
            message = message.replace("~POTIONS~", str(player.potions))
            valid_choices = VALID_RPS_CHOICES + [POTION_CHOICE]
            repeat_message = RPS_POTION_REPEAT_MESSAGE
        else:
            message = RPS_MESSAGE
            valid_choices = VALID_RPS_CHOICES
            repeat_message = RPS_REPEAT_MESSAGE

        choice = input(message)

        # Validate the player's choice.
        while choice not in valid_choices:
            choice = input(repeat_message)

        # Drinking a potion is not a throw, so go around again.
        # use_potion() prints what happened, including when the
        # potion could not be used because health is already full.
        if choice == POTION_CHOICE:
            use_potion(player)
            print()
            continue

        # The player's input is currently a string.
        # Convert it to an integer.
        return int(choice)


def rps(player: Player, enemy: Enemy) -> int:
    """
    Run one Rock-Paper-Scissors round.

    The function should:
    1. Ask the player to choose Rock, Paper, or Scissors
       (they may drink Health Potions first).
    2. Validate the player's choice.
    3. Convert the player's valid choice to an integer.
    4. Generate the enemy's choice.
    5. Determine the winner using determine_rps_winner().
    6. Return the result of the round.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
    """

    # Ask the player to choose Rock, Paper, or Scissors.
    # choose_throw() validates the choice, converts it to an integer,
    # and lets the player drink a Health Potion before throwing.
    player_rps_choice_int = choose_throw(player)

    # Ask the Enemy object to generate its RPS choice.
    # HINT: Look at the Enemy methods in game_utils.py.
    # The enemy chooses BEFORE this throw is recorded, so the final boss
    # can study the player's past throws but cannot see the current one.
    enemy_rps_choice = enemy.rps_choice(player)

    # Remember this throw.
    player.rps_history.append(player_rps_choice_int)

    # Determine who won the round.
    rps_outcome =  determine_rps_winner(player_rps_choice_int, enemy_rps_choice)

    return rps_outcome


def flee(player):
    """
    Display a message indicating that the player fled the battle
    and returned to town.
    """

    print(f"{player.name} flees from battle and returns to town.")


def defeat(player):
    """
    Handle the player losing the battle.

    The function should:
    1. Tell the player that their health reached zero.
    2. Display a game-over message.
    3. Pause until the player presses Enter.
    4. End the program.
    """

    print(f"{player.name}'s health has reached {player.health}.")
    print(f"Game over, man. Game over...\n{player.name} has died.")

    # Pause before ending the program.
    # Hint: use an input() without assignment
    input("Press enter to continue...")

    # End the program.
    sys.exit()


def victory(player: Player, enemy: Enemy):
    """
    Handle the player winning the battle.

    The function should:
    1. Display a message identifying the defeated enemy.
    2. Generate a random gold reward from the enemy's minimum
       gold through its maximum gold.
    3. Display the amount of gold earned.
    4. Add the gold reward to the player's money.

    Args:
        player: The Player object representing the current player.
        enemy: The defeated Enemy object.
    """

    print()

    # Display the defeated enemy's name.
    print(f"{player.name} has defeated {enemy.name}")

    # Generate a random reward using the enemy's gold range.
    gold = random.randint(enemy.min_gold, enemy.max_gold)

    print(f"{player.name} has won {gold} gold.")

    # Add the reward to the player's money.
    player.money += gold

    award_loot(player, enemy)


#######################################################
# MAIN FUNCTIONS
#######################################################

def fight(player: Player, enemy: Enemy, floor: int = None) -> str:
    """
    Run one complete fight against the given enemy.

    The narrator describes the big moments of the fight: the enemy
    appearing, and the player winning, dying, or running away.
    Individual Rock-Paper-Scissors rounds are not narrated.

    The function should:
    1. Display the enemy's ASCII art, if it has any, and narrate
       the enemy appearing.
    2. Ask the player once whether they want to fight or run.
    3. If the player runs:
       - call flee()
       - end the fight
    4. If the player fights:
       - repeatedly play Rock-Paper-Scissors rounds
       - apply the result of each round
       - continue until either the player or enemy has
         health of 0 or less
    5. If the player is defeated, call defeat(), which ends the game.
    6. If the enemy is defeated, call victory().

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object the player is facing.
        floor: The dungeon floor the fight is on. It is only used
            by the narrator, so it can be left out.

    Returns:
        "won" if the player defeated the enemy.
        "fled" if the player ran away.
    """

    # Show the enemy's art, if it has any.
    if enemy.art:
        print(enemy.art)

    # The final boss gets its own, more dramatic, narration.
    if enemy.is_boss:
        encounter_event = "boss_encounter"
        victory_event = "boss_victory"
    else:
        encounter_event = "encounter"
        victory_event = "victory"

    # Narrate the enemy appearing.
    print(narrate(encounter_event, player=player, enemy=enemy, floor=floor))
    print()

    # Ask the player whether they want to fight or run.
    fight_run_choice = fight_or_run(player, enemy)

    # Choice "2" means run.
    if fight_run_choice == "2":
        print(narrate("flee", player=player, enemy=enemy, floor=floor))
        flee(player)
        input("Press Enter to continue...")
        return "fled"

    # Choice "1" means fight.
    # Start by assuming that the fight is still going
    # and that there is no winner yet.
    fights_over = False
    winner = ""

    # Continue until the fight ends.
    while not fights_over:

        # Play one RPS round.
        rps_outcome = rps(player, enemy)

        # Apply damage based on the outcome.
        handle_outcome(rps_outcome, player, enemy)

        # A fallen player who owns a Revival Feather is brought back
        # with half of their max health, and the fight goes on.
        # use_revival_feather() does nothing if the player is still
        # alive or has no feather, and the feather is used up.
        if player.health < 1:
            use_revival_feather(player)

        # Check whether either character has reached zero health.
        fights_over, winner = check_if_win_or_dead(player, enemy)

        # Pause between rounds if the fight is still going.
        if not fights_over:
            input("Press Enter to continue...")

    # If the enemy won, the game ends here.
    if winner == "enemy":
        print()
        print(narrate("defeat", player=player, enemy=enemy, floor=floor))
        defeat(player)

    # Otherwise the player won.
    print()
    print(narrate(victory_event, player=player, enemy=enemy, floor=floor))
    victory(player, enemy)

    # Pause before moving on.
    input("Press Enter to continue...")
    return "won"


def battle(player: Player):
    """
    Send the player into the dungeon.

    game.py calls this function when the player chooses the dungeon
    from the town menu. The dungeon itself lives in dungeon.py.

    Args:
        player: The Player object representing the current player.
    """

    # This import is inside the function on purpose.
    # dungeon.py imports fight() from this file, so importing dungeon
    # at the top of this file would make the two files import each
    # other in a circle and crash when the game starts.
    from dungeon import explore_dungeon

    explore_dungeon(player)
