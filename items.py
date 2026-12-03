from game_utils import Player
from constants import POTION_HEAL_AMOUNT

def use_potion(player: Player):
    """Use one potion to restore the player's health."""

    # Check whether the player has a potion.
    if player.potions <= 0:
        print("You do not have any potions.")
        return False

    # Check whether the player is defeated.
    if player.health <= 0:
        print("You cannot use a potion when defeated.")
        return False

    # Check whether the player's health is full.
    if player.health >= player.max_health:
        print("Your health is already full.")
        return False

    # Restore health without exceeding maximum health.
    player.health = min(
        player.health + POTION_HEAL_AMOUNT,
        player.max_health
    )

    # Remove one potion from the inventory.
    player.potions -= 1

    print("You used a Health Potion!")
    print(f"Your health is now {player.health}.")
    return True


def use_revival_feather(player: Player):
    """Revive a defeated player using a Revival Feather."""

    # Check whether the player owns a feather.
    if not player.has_revival_feather:
        return False

    # Check whether the player is still alive.
    if player.health > 0:
        return False

    # Restore half of the player's maximum health.
    player.health = max(1, player.max_health // 2)

    # Consume the Revival Feather.
    player.has_revival_feather = False

    print("Your Revival Feather brought you back to life!")
    print(f"Your health is now {player.health}.")
    return True
