# ============================================================
# ENEMIES.PY - the enemy roster and loot drops
#
# This file does three things:
#   1. Describes every regular enemy (stats, weaknesses, loot).
#   2. Picks a fresh enemy for a dungeon floor
#      (create_enemy_for_floor).
#   3. Hands out an enemy's loot when it is defeated (award_loot).
#
# The final boss is NOT in this file. Floor DUNGEON_FLOORS is
# handled separately in dungeon.py (and later boss.py).
#
# Throw numbers used in damage_multipliers:
#   1 = Rock, 2 = Paper, 3 = Scissors
# A multiplier of 0.5 means the enemy RESISTS that throw (half
# damage). A multiplier of 2 means the enemy is WEAK to it
# (double damage). Throws that are not listed deal normal damage.
# ============================================================
import random

from game_utils import Enemy, Player
from art import ENEMY_ART
from constants import (
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_MAX_DAMAGE_BONUS,
    MAX_POTIONS,
)

# Chance (0.0 to 1.0) that a defeated enemy drops loot.
# 1.0 means it always drops something. Try 0.75 for a bit of luck.
LOOT_DROP_CHANCE = 1.0

# If the player cannot use a drop (already owns the one-time item,
# or is carrying the maximum number of potions), they get this much
# gold instead so the drop is never wasted.
UNUSABLE_LOOT_GOLD = 5


#######################################################
# THE ROSTER
#
# Each enemy is described by a dictionary. Enemies are grouped
# into tiers; deeper floors use tougher tiers:
#   Tier 1 = floors 1-2, Tier 2 = floors 3-4, Tier 3 = floor 5+
#
# "loot" lists the items the enemy can drop. One is chosen at
# random when the enemy is defeated. Item names match the shop.
#######################################################

ENEMY_ROSTER = {

    # ---------- Tier 1: floors 1-2 ----------
    1: [
        {
            "name": "Gravel Imp",
            "health": 6,
            "min_damage": 1,
            "max_damage": 3,
            # A pile of pebbles. Paper smothers it.
            "damage_multipliers": {2: 2},
            "min_gold": 3,
            "max_gold": 6,
            "loot": ["Health Potion"],
        },
        {
            "name": "Scrap Bat",
            "health": 7,
            "min_damage": 1,
            "max_damage": 3,
            # Flimsy scraps of parchment. Scissors shred it.
            "damage_multipliers": {3: 2},
            "min_gold": 3,
            "max_gold": 6,
            "loot": ["Health Potion"],
        },
    ],

    # ---------- Tier 2: floors 3-4 ----------
    2: [
        {
            "name": "Rock Monster",
            "health": 12,
            "min_damage": 2,
            "max_damage": 4,
            # Made of stone: takes half damage from Rock.
            "damage_multipliers": {1: 0.5},
            "min_gold": 5,
            "max_gold": 9,
            "loot": ["Weighted Rock"],
        },
        {
            "name": "Paper Golem",
            "health": 12,
            "min_damage": 2,
            "max_damage": 4,
            # Made of paper: takes double damage from Scissors.
            "damage_multipliers": {3: 2},
            "min_gold": 5,
            "max_gold": 9,
            "loot": ["Paper Armor"],
        },
        {
            "name": "Snip, the Scissor-Handed Tailor",
            "health": 10,
            "min_damage": 2,
            "max_damage": 5,
            # Hits hard, but a Rock smashes those delicate blades:
            # takes double damage from Rock.
            "damage_multipliers": {1: 2},
            "min_gold": 5,
            "max_gold": 9,
            "loot": ["Sharpened Scissors"],
        },
    ],

    # ---------- Tier 3: floor 5 ----------
    3: [
        {
            "name": "Origami Drake",
            "health": 14,
            "min_damage": 2,
            "max_damage": 5,
            # Folded paper resists Paper but is cut by Scissors.
            "damage_multipliers": {2: 0.5, 3: 2},
            "min_gold": 8,
            "max_gold": 12,
            "loot": ["Revival Feather", "Health Potion"],
        },
        {
            "name": "Shard Knight",
            "health": 15,
            "min_damage": 2,
            "max_damage": 5,
            # Armor of broken blades turns Scissors aside
            # but shatters under a Rock.
            "damage_multipliers": {3: 0.5, 1: 2},
            "min_gold": 8,
            "max_gold": 12,
            "loot": ["Sharpened Scissors", "Revival Feather"],
        },
    ],
}


#######################################################
# BUILDING ENEMIES
#######################################################

def get_tier_for_floor(floor: int) -> int:
    """
    Decide which tier of enemies appears on a floor.

    Floors 1-2 use tier 1, floors 3-4 use tier 2, and floor 5
    and deeper use tier 3.

    Args:
        floor: The floor number, starting at 1.

    Returns:
        The tier number (1, 2, or 3).
    """

    if floor <= 2:
        return 1
    elif floor <= 4:
        return 2
    else:
        return 3


def build_enemy(template: dict) -> Enemy:
    """
    Turn one roster entry into a brand new Enemy object.

    A new Enemy is built every time so that damage taken in one
    fight never carries over to the next fight with the same type
    of enemy. The multiplier dictionary and loot list are copied
    for the same reason.

    Args:
        template: One dictionary from ENEMY_ROSTER.

    Returns:
        A new Enemy with its ASCII art attached.
    """

    return Enemy(
        name=template["name"],
        health=template["health"],
        min_damage=template["min_damage"],
        max_damage=template["max_damage"],
        damage_multipliers=dict(template["damage_multipliers"]),
        art=ENEMY_ART.get(template["name"], ""),
        min_gold=template["min_gold"],
        max_gold=template["max_gold"],
        loot=list(template["loot"]),
    )


def create_enemy_for_floor(floor: int) -> Enemy:
    """
    Pick a random enemy that suits the given floor.

    dungeon.py calls this for every floor except the last one,
    which belongs to the final boss.

    Args:
        floor: The floor number, starting at 1.

    Returns:
        A brand new Enemy object.
    """

    tier = get_tier_for_floor(floor)
    template = random.choice(ENEMY_ROSTER[tier])
    return build_enemy(template)


#######################################################
# LOOT
#
# Each loot function gives the item to the player exactly the way
# the shop in store.py would. It returns True if the player
# received the item, or False if they could not use it.
#######################################################

def _loot_weighted_rock(player: Player) -> bool:
    if player.has_weighted_rock:
        return False
    player.has_weighted_rock = True
    player.update_min_dmg(ROCK_MIN_DAMAGE_BONUS)
    print(f"Your minimum damage rose to {player.min_damage}.")
    return True


def _loot_paper_armor(player: Player) -> bool:
    if player.has_paper_armor:
        return False
    player.has_paper_armor = True
    # Like the shop, this raises max health but does not heal.
    player.update_max_health(PAPER_MAX_HEALTH_BONUS)
    print(f"Your max health rose to {player.max_health}.")
    return True


def _loot_sharpened_scissors(player: Player) -> bool:
    if player.has_sharpened_scissors:
        return False
    player.has_sharpened_scissors = True
    player.update_max_dmg(SCISSORS_MAX_DAMAGE_BONUS)
    print(f"Your maximum damage rose to {player.max_damage}.")
    return True


def _loot_health_potion(player: Player) -> bool:
    if player.potions >= MAX_POTIONS:
        return False
    player.potions += 1
    print(f"You now carry {player.potions} Health Potion(s).")
    return True


def _loot_revival_feather(player: Player) -> bool:
    if player.has_revival_feather:
        return False
    player.has_revival_feather = True
    print("It will bring you back if you fall in battle.")
    return True


# Maps an item name (as written in the roster) to its loot function.
LOOT_HANDLERS = {
    "Weighted Rock": _loot_weighted_rock,
    "Paper Armor": _loot_paper_armor,
    "Sharpened Scissors": _loot_sharpened_scissors,
    "Health Potion": _loot_health_potion,
    "Revival Feather": _loot_revival_feather,
}


def award_loot(player: Player, enemy: Enemy):
    """
    Give the player the loot dropped by a defeated enemy.

    battle_ground.victory() calls this after paying out the gold.

    The function:
    1. Does nothing if the enemy has no loot, or the drop roll
       (LOOT_DROP_CHANCE) fails.
    2. Picks one item at random from enemy.loot.
    3. Gives it to the player, if the player can use it.
    4. If the player cannot use it (already owns a one-time item,
       or is carrying the maximum number of potions), pays
       UNUSABLE_LOOT_GOLD gold instead.

    Args:
        player: The Player object that won the fight.
        enemy: The defeated Enemy object.

    Returns:
        The name of the item that dropped, or None if nothing did.
    """

    if not enemy.loot:
        return None

    if random.random() >= LOOT_DROP_CHANCE:
        return None

    item = random.choice(enemy.loot)
    handler = LOOT_HANDLERS.get(item)

    # An item name with no handler is a typo in the roster.
    # Skip it quietly rather than crash in the middle of a game.
    if handler is None:
        return None

    print(f"{enemy.name} dropped: {item}!")

    if not handler(player):
        player.money += UNUSABLE_LOOT_GOLD
        print(
            f"You cannot use another {item}, so you sell it "
            f"for {UNUSABLE_LOOT_GOLD} gold."
        )

    return item


if __name__ == "__main__":
    # Run "python enemies.py" to print the whole roster.
    names = {1: "Rock", 2: "Paper", 3: "Scissors"}
    for tier, roster in ENEMY_ROSTER.items():
        print(f"\nTIER {tier}")
        for e in roster:
            notes = []
            for throw, mult in e["damage_multipliers"].items():
                word = "resists" if mult < 1 else "weak to"
                notes.append(f"{word} {names[throw]} (x{mult})")
            print(
                f"  {e['name']:<34} HP {e['health']:>2}  "
                f"DMG {e['min_damage']}-{e['max_damage']}  "
                f"gold {e['min_gold']}-{e['max_gold']}"
            )
            print(f"      {', '.join(notes)}")
            print(f"      loot: {', '.join(e['loot'])}")