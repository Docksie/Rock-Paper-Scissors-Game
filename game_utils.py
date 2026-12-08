import random

class Player:
    def __init__(
            self,
            name:str,
            max_health:int,
            money:int,
            min_damage:int,
            max_damage:int):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.money = money
        self.has_weighted_rock = False
        self.has_paper_armor = False
        self.has_sharpened_scissors = False
        self.has_crown = False

        # Consumable items bought in the shop.
        self.potions = 0
        self.has_revival_feather = False

        # Every Rock (1), Paper (2), or Scissors (3) the player has thrown,
        # oldest first. The final boss studies this list.
        self.rps_history = []

    def take_damage(self, dmg:int):
        # Health never drops below 0, so the game never shows
        # a negative number when the player is defeated.
        self.health = max(0, self.health - dmg)

    def refill_health(self):
        self.health = self.max_health

    def pay_gold(self, price:int):
        self.money -= price

    def update_min_dmg(self, bonus:int):
        self.min_damage += bonus

    def update_max_dmg(self, bonus:int):
        self.max_damage += bonus

    def update_max_health(self, bonus:int):
        self.max_health += bonus


class Enemy:
    def __init__(
            self,
            name:str,
            health:int,
            min_damage:int,
            max_damage:int,
            damage_multipliers:dict = None,
            art:str = "",
            min_gold:int = 5,
            max_gold:int = 10,
            loot:list = None,
            is_boss:bool = False):
        self.name = name
        self.health = health
        self.min_damage = min_damage
        self.max_damage = max_damage

        # Resistances and vulnerabilities.
        # Maps a throw (1 = Rock, 2 = Paper, 3 = Scissors) to how much the
        # damage from that throw is multiplied by.
        # Example: {1: 0.5} takes half damage from Rock.
        # Example: {3: 2} takes double damage from Scissors.
        # Throws that are not listed deal normal damage.
        if damage_multipliers is None:
            damage_multipliers = {}
        self.damage_multipliers = damage_multipliers

        # ASCII art shown when the fight starts. "" means no art.
        self.art = art

        # The gold reward for defeating this enemy is a random
        # amount from min_gold through max_gold.
        self.min_gold = min_gold
        self.max_gold = max_gold

        # Names of the items this enemy can drop when defeated.
        if loot is None:
            loot = []
        self.loot = loot

        # True only for the final boss. The narrator uses this to
        # pick more dramatic lines.
        self.is_boss = is_boss

    def rps_choice(self, player:Player = None):
        # A normal enemy picks at random and ignores the player.
        # The final boss overrides this method and uses player.rps_history.
        return random.randint(1,3)

    def take_damage(self, dmg:int):
        # Health never drops below 0.
        self.health = max(0, self.health - dmg)

    def damage_multiplier(self, rps_choice:int):
        # Return this enemy's multiplier for one throw.
        # A throw that is not listed deals normal damage (multiplier of 1).
        return self.damage_multipliers.get(rps_choice, 1)
