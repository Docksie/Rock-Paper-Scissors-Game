from game_utils import Player

POTION_HEAL_AMOUNT = 10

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