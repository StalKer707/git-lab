import random
from ..combat.combatant import Combatant
from ..combat.hit import Hit
from ..defense.damage import Damage

class Enemy(Combatant):
    def __init__(self, name="Гоблин", health=55, damage=9):
        self._name = name
        self._health = health
        self.damage = damage

    @property
    def name(self): return self._name
    @property
    def health(self): return self._health
    def is_alive(self): return self._health > 0
    def roll_damage(self): return Hit(random.randint(max(1, self.damage-3), self.damage+3))
    def receive_hit(self, amount):
        result = Damage(max(1, amount))
        self._health = max(0, self._health - result.amount)
        return result

# Decorator: добавляет врагу усиления, не меняя исходный класс
class EnemyDecorator(Combatant):
    def __init__(self, wrapped):
        self.wrapped = wrapped
    @property
    def name(self): return self.wrapped.name
    @property
    def health(self): return self.wrapped.health
    def is_alive(self): return self.wrapped.is_alive()
    def receive_hit(self, amount): return self.wrapped.receive_hit(amount)
    def roll_damage(self): return self.wrapped.roll_damage()

class StrongEnemy(EnemyDecorator):
    @property
    def name(self): return "Усиленный " + self.wrapped.name
    def roll_damage(self):
        hit = self.wrapped.roll_damage()
        return Hit(hit.damage + 5, hit.critical)

class ArmoredEnemy(EnemyDecorator):
    def receive_hit(self, amount):
        return self.wrapped.receive_hit(max(1, amount - 4))

class DoubleStrikeEnemy(EnemyDecorator):
    def roll_damage(self):
        hit = self.wrapped.roll_damage()
        return Hit(hit.damage * 2, hit.critical)

class HauntedWeapon(Enemy):
    """Оружие, захваченное духом, выступает противником в особняке."""
    def __init__(self):
        super().__init__("Одержимый меч", 70, 13)
