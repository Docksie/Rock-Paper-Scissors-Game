
import json
from game_utils import Player

SAVE_FILE = "savegame.json"


def save_game(player):
    # Store the player's information in a dictionary.
    player_data = {
        "name": player.name,
        "max_health": player.max_health,
        "health": player.health,
        "min_damage": player.min_damage,
        "max_damage": player.max_damage,
        "money": player.money,
        "has_weighted_rock": player.has_weighted_rock,
        "has_paper_armor": player.has_paper_armor,
        "has_sharpened_scissors": player.has_sharpened_scissors,
        "has_crown": player.has_crown,
        "potions": player.potions,
        "has_revival_feather": player.has_revival_feather,
        "rps_history": player.rps_history
    }

    # Write the player's information to a JSON file.
    with open(SAVE_FILE, "w") as file:
        json.dump(player_data, file, indent=4)

    print("Game saved successfully!")


def load_game():
    try:
        # Read the saved player's information.
        with open(SAVE_FILE, "r") as file:
            player_data = json.load(file)

        # Create the player using the saved information.
        player = Player(
            name=player_data["name"],
            max_health=player_data["max_health"],
            money=player_data["money"],
            min_damage=player_data["min_damage"],
            max_damage=player_data["max_damage"]
        )

        # Restore the remaining player attributes.
        player.health = player_data["health"]
        player.has_weighted_rock = player_data["has_weighted_rock"]
        player.has_paper_armor = player_data["has_paper_armor"]
        player.has_sharpened_scissors = player_data["has_sharpened_scissors"]
        player.has_crown = player_data["has_crown"]
        player.potions = player_data["potions"]
        player.has_revival_feather = player_data["has_revival_feather"]
        player.rps_history = player_data["rps_history"]

        print("Game loaded successfully!")
        return player

    except FileNotFoundError:
        print("No saved game found.")
        return None

    except json.JSONDecodeError:
        print("The save file is corrupted.")
        return None

    except KeyError:
        print("The save file is missing required player data.")
        return None