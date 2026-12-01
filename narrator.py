# ============================================================
# DUNGEON NARRATOR
#
# Adds AI-written flavor text to the game.
#
# How it works:
#   1. The game calls narrate() with what just happened.
#   2. narrate() asks our narrator server for a line of narration.
#      The server holds the API key, so nobody needs one to play.
#   3. If the server cannot be reached (no internet, server down,
#      too slow), narrate() returns a pre-written line instead.
#
# narrate() never crashes the game and always returns a string.
#
# Example:
#   from narrator import narrate
#   print(narrate("encounter", player=player, enemy=enemy, floor=2))
# ============================================================
import json
import os
import random
import textwrap
import urllib.error
import urllib.request

# The address of the deployed narrator server (see narrator_server/README.md).
# Leave it as "" to always use the pre-written lines.
NARRATOR_URL = "https://rps-dungeon-narrator.docksie.workers.dev"

# How long to wait for the server before using a pre-written line.
TIMEOUT_SECONDS = 8

# After this many failures in a row, stop trying for the rest of the game
# so an offline player is not left waiting on every line.
MAX_FAILURES = 2

LINE_WIDTH = 70

# Pre-written lines, used whenever the AI narrator is unavailable.
# ~PLAYER~, ~ENEMY~, and ~FLOOR~ are replaced the same way as in text.py.
FALLBACK_LINES = {
    "enter_dungeon": [
        "The dungeon mouth yawns before you, ~PLAYER~. Somewhere below, knuckles crack.",
        "Cold air rolls up the stairs. You flex your throwing hand and step inside.",
    ],
    "enter_floor": [
        "You descend to floor ~FLOOR~. The torches burn lower here.",
        "Floor ~FLOOR~. The walls are scratched with the tally marks of old matches.",
    ],
    "encounter": [
        "~ENEMY~ steps out of the dark and raises a fist. There is only one way this ends.",
        "~ENEMY~ blocks the passage, already counting to three.",
    ],
    "round_win": [
        "Your hand lands true and ~ENEMY~ staggers.",
        "A clean throw. ~ENEMY~ did not see it coming.",
    ],
    "round_loss": [
        "~ENEMY~ reads you like a book, and it hurts.",
        "Wrong hand. ~ENEMY~ makes you pay for it.",
    ],
    "round_draw": [
        "Your hands mirror each other. Nobody moves, and nobody bleeds.",
        "A tie. You and ~ENEMY~ glare at each other and reset.",
    ],
    "victory": [
        "~ENEMY~ crumples. The dungeon is one fist quieter.",
        "~ENEMY~ falls, beaten fair and square by the oldest rules there are.",
    ],
    "defeat": [
        "Your hand falls open for the last time. The dungeon keeps what it wins.",
        "~ENEMY~ stands over you. Best two out of three is not an option down here.",
    ],
    "flee": [
        "You run. Behind you, ~ENEMY~ lowers a very disappointed fist.",
        "Discretion wins this round. You scramble back the way you came.",
    ],
    "loot": [
        "Something glints in the rubble. Finders, keepers.",
        "The dungeon pays its debts, grudgingly.",
    ],
    "return_to_town": [
        "You climb back toward daylight. The dungeon will wait.",
        "Town smells like bread and safety. You earned both.",
    ],
    "boss_encounter": [
        "~ENEMY~ rises from the throne. It has been watching how you play, ~PLAYER~.",
        "The final chamber. ~ENEMY~ already knows your favorite hand.",
    ],
    "boss_victory": [
        "~ENEMY~ falls, and the Crown of the Three Hands is yours.",
        "The last throw lands. The crown rolls to your feet, ~PLAYER~.",
    ],
}

# Used if the game asks about an event that is not in FALLBACK_LINES.
DEFAULT_LINE = "The dungeon holds its breath."

_failures_in_a_row = 0


def _name_of(thing) -> str:
    """Accept a Player/Enemy object or a plain string, and return the name."""
    if thing is None:
        return ""
    if isinstance(thing, str):
        return thing
    return str(getattr(thing, "name", ""))


def _fallback(event: str, player: str, enemy: str, floor) -> str:
    """Pick a pre-written line for this event and fill in the names."""
    line = random.choice(FALLBACK_LINES.get(event, [DEFAULT_LINE]))
    line = line.replace("~PLAYER~", player or "adventurer")
    line = line.replace("~ENEMY~", enemy or "your foe")
    line = line.replace("~FLOOR~", str(floor) if floor else "the next")
    return line


def _ask_server(event: str, player: str, enemy: str, floor, detail: str) -> str:
    """Ask the narrator server for a line. Raises an error if it fails."""
    url = os.environ.get("NARRATOR_URL", NARRATOR_URL).rstrip("/")
    if not url:
        raise ValueError("no narrator server configured")

    payload = {
        "event": event,
        "player": player,
        "enemy": enemy,
        "floor": floor,
        "detail": detail,
    }
    request = urllib.request.Request(
        url + "/narrate",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "rps-dungeon-game",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        reply = json.loads(response.read().decode("utf-8"))

    text = str(reply.get("text", "")).strip()
    if not text:
        raise ValueError("narrator server sent no text")
    return text


def _tidy(text: str) -> str:
    """Make the text safe for any terminal and wrap it to the line width."""
    for fancy, plain in (
        ("‘", "'"), ("’", "'"),
        ("“", '"'), ("”", '"'),
        ("—", " - "), ("–", "-"), ("…", "..."),
    ):
        text = text.replace(fancy, plain)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = " ".join(text.split())
    return textwrap.fill(text, width=LINE_WIDTH)


def narrate(event: str, player=None, enemy=None, floor=None, detail: str = "") -> str:
    """
    Return a line of narration for something that just happened.

    Args:
        event: What happened. One of the keys in FALLBACK_LINES, such as
            "enter_floor", "encounter", "victory", or "boss_encounter".
        player: The Player object (or the player's name as a string).
        enemy: The Enemy object (or the enemy's name as a string).
        floor: The current dungeon floor number, if there is one.
        detail: An optional short note for the narrator, such as
            "the player won with Rock". Keep it under 120 characters.

    Returns:
        The narration as a string, already wrapped to fit the screen.
        This function never raises an error: if the AI narrator cannot
        be reached, a pre-written line is returned instead.
    """
    global _failures_in_a_row

    player_name = _name_of(player)
    enemy_name = _name_of(enemy)

    if _failures_in_a_row < MAX_FAILURES:
        try:
            text = _ask_server(event, player_name, enemy_name, floor, detail)
            _failures_in_a_row = 0
            return _tidy(text)
        except (urllib.error.URLError, OSError, ValueError):
            # Covers no internet, timeouts, server errors, and bad replies.
            _failures_in_a_row += 1

    return _tidy(_fallback(event, player_name, enemy_name, floor))


if __name__ == "__main__":
    # Run "python narrator.py" to preview one line for every event.
    for demo_event in FALLBACK_LINES:
        print(f"[{demo_event}]")
        print(narrate(demo_event, player="Tester", enemy="Rock Monster", floor=3))
        print()
