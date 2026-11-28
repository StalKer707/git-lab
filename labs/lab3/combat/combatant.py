from abc import ABC, abstractmethod
from .hit import Hit
from ..defense.damage import Damage

class Combatant(ABC):
    @property
    @abstractmethod
    def name(self): ...

    @property
    @abstractmethod
    def health(self): ...

    @abstractmethod
    def is_alive(self) -> bool: ...

    @abstractmethod
    def roll_damage(self) -> Hit: ...

    @abstractmethod
    def receive_hit(self, amount: int) -> Damage: ...
