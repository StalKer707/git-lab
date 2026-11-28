from abc import ABC, abstractmethod
from ..combat.hit import Hit

# Strategy: тактику можно менять во время выполнения программы
class CombatStrategy(ABC):
    @abstractmethod
    def choose_hit(self, attacker) -> Hit: ...

class AggressiveStrategy(CombatStrategy):
    def choose_hit(self, attacker):
        hit = attacker.roll_damage()
        return Hit(int(hit.damage * 1.35), hit.critical)

class CarefulStrategy(CombatStrategy):
    def choose_hit(self, attacker):
        hit = attacker.roll_damage()
        return Hit(max(1, int(hit.damage * 0.9)), hit.critical)

class BalancedStrategy(CombatStrategy):
    def choose_hit(self, attacker):
        return attacker.roll_damage()
