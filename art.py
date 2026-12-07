# ============================================================
# ART.PY - ASCII art for every enemy
#
# Each drawing is a raw string (r"""...""") so that the
# backslashes in the art are not treated as escape codes.
# .strip("\n") removes the blank first and last lines but keeps
# the indentation, so the drawings stay lined up.
#
# enemies.py looks the art up by enemy name using ENEMY_ART at
# the bottom of this file. To add art for a new enemy, draw it,
# give it a constant, and add it to ENEMY_ART.
#
# Run "python art.py" to preview every drawing.
# ============================================================


GRAVEL_IMP_ART = r"""
   /\       /\
  /  \_____/  \
  \  (o) (o)  /
   \    v    /
 .--'-.___.-'--.
 \_/ |     | \_/
     |_|_|_|    
""".strip("\n")


SCRAP_BAT_ART = r"""
      /\             /\
      /  \  /\ /\  /  \
    / /\ \ (o   o) / /\ \
  / /  \ \ ( vvv ) / /  \ \
 /_/    \_\ \_^_/ /_/    \_\
""".strip("\n")


ROCK_MONSTER_ART = r"""
  _.-'^^^^^'-._
 .'           '.
 /   (o) (o)   \
 |      V      |
 |   |WWWWW|   |
 |   '-----'   |
(_)\_________/(_)
   |__|   |__|  
""".strip("\n")


PAPER_GOLEM_ART = r"""
    ._______.
    | o   o |
    |  ___  |
  .-'-------'-.
  /|  ~ ~ ~  |\
  ||  ~ ~ ~  ||
 \_|  ~ ~ ~  |_/
   |__|   |__|   
""".strip("\n")


SNIP_TAILOR_ART = r"""
       _____
      /     \
     |  o o  |
      \  ^  /
  \ /  |===|  \ /
  X   _|   |_   X
 / \  /|   |\  / \
 (   ) |   | (   )
 \_/   |___|   \_/
""".strip("\n")


ORIGAMI_DRAKE_ART = r"""
       /\   /\
      /  \_/  \
  /|    (o o)    |\
  / |  \  V  /  | \
 /__|  \_____/  |__\
    \_/ \___/ \_/
         \_/
""".strip("\n")


SHARD_KNIGHT_ART = r"""
          /V\
       __|   |__
      |  (o o)  |
      |   ___   |
    /\  \|___|/  /\
   /  \  |   |  /  \
  / /\ \ |   | / /\ \
 /_/  \_\|___|/_/  \_\
     \_/       \_/
""".strip("\n")


# The final boss, guarding the Crown of the Three Hands.
# His name is part of the drawing, so the banner is shown with it.
PYTHON_PETE_ART = r"""
~*~  P Y T H O N   P E T E  ~*~
     _.-'======='-._
   .'   ,       ,   '.
  /    (@)     (@)    \
 |        \___/        |
 |      \ |vvv| /      |
  \      \'---'/      /
   '.     \   /     .'
     '-._  \_/  _.-'
    .-'~~~~~~~~~~~'-.
   .' <><><>O<><><> '.
  ( <><><><>O<><><><> )
   '. <><><>O<><><> .'
    '-.___________.-'
""".strip("\n")


# The enemy's name (exactly as it appears in enemies.py) mapped to
# its drawing. enemies.py uses this when it builds an Enemy.
ENEMY_ART = {
    "Gravel Imp": GRAVEL_IMP_ART,
    "Scrap Bat": SCRAP_BAT_ART,
    "Rock Monster": ROCK_MONSTER_ART,
    "Paper Golem": PAPER_GOLEM_ART,
    "Snip, the Scissor-Handed Tailor": SNIP_TAILOR_ART,
    "Origami Drake": ORIGAMI_DRAKE_ART,
    "Shard Knight": SHARD_KNIGHT_ART,
    "Python Pete": PYTHON_PETE_ART,
}


if __name__ == "__main__":
    for enemy_name, enemy_art in ENEMY_ART.items():
        print(f"\n--- {enemy_name} ---")
        print(enemy_art)