from abc import ABC, abstractmethod
from .damage import Damage

# Chain of Responsibility: каждый обработчик может поглотить часть урона
class DefenseHandler(ABC):
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, damage: Damage) -> Damage:
        self.apply(damage)
        if self.next_handler:
            return self.next_handler.handle(damage)
        return damage

    @abstractmethod
    def apply(self, damage: Damage) -> None:
        pass

class ArmorHandler(DefenseHandler):
    def __init__(self, defense: float, next_handler=None):
        super().__init__(next_handler)
        self.defense = max(0.0, min(defense, 0.9))

    def apply(self, damage: Damage) -> None:
        damage.absorb(int(damage.amount * self.defense))

class ShieldHandler(DefenseHandler):
    def __init__(self, shield_points: int, next_handler=None):
        super().__init__(next_handler)
        self.shield_points = max(0, shield_points)

    def apply(self, damage: Damage) -> None:
        absorbed = min(self.shield_points, damage.amount)
        self.shield_points -= absorbed
        damage.absorb(absorbed)
