from ..combat.combatant import Combatant
from ..combat.hit import Hit
from ..defense.damage import Damage
from ..defense.handlers import ArmorHandler, ShieldHandler

class Hero(Combatant):
    # Builder: сложный объект собирается пошагово
    class Builder:
        def __init__(self):
            self._name = None
            self._health = 100
            self._damage = 15
            self._armor = 0.15
            self._gold = 50
            self._level = 1

        def set_name(self, value): self._name = value; return self
        def set_health(self, value): self._health = value; return self
        def set_damage(self, value): self._damage = value; return self
        def set_armor(self, value): self._armor = value; return self
        def set_gold(self, value): self._gold = value; return self
        def set_level(self, value): self._level = value; return self

        def build(self):
            if not self._name or not self._name.strip():
                raise ValueError("У героя должно быть имя")
            if min(self._health, self._damage, self._level) <= 0 or self._gold < 0:
                raise ValueError("Некорректные характеристики героя")
            return Hero(self)

    def __init__(self, builder):
        self._name = builder._name
        self.max_health = builder._health
        self._health = builder._health
        self.damage = builder._damage
        self.armor = builder._armor
        self.gold = builder._gold
        self.level = builder._level
        self.achievements = set()
        self._defense_chain = ArmorHandler(self.armor, ShieldHandler(5))

    @property
    def name(self): return self._name
    @property
    def health(self): return self._health

    def is_alive(self): return self._health > 0
    def roll_damage(self): return Hit(self.damage)

    def receive_hit(self, amount):
        damage = Damage(amount)
        self._defense_chain.handle(damage)
        self._health = max(0, self._health - damage.amount)
        return damage

    def rest(self):
        self._health = self.max_health
