from .hit import Hit

class Battle:
    def __init__(self, hero, enemy, strategy, observers=()):
        self.hero = hero
        self.enemy = enemy
        self.strategy = strategy
        self.observers = list(observers)
        self.round = 0

    def run(self):
        print(f"\n=== Бой: {self.hero.name} против {self.enemy.name} ===")
        while self.hero.is_alive() and self.enemy.is_alive():
            self.round += 1
            self._attack(self.hero, self.enemy)
            if self.enemy.is_alive():
                self._attack(self.enemy, self.hero)
        winner = self.hero.name if self.hero.is_alive() else self.enemy.name
        print(f"Победитель: {winner}")
        for observer in self.observers:
            observer.on_battle_finished(self.hero, self.enemy, self.hero.is_alive())
        return self.hero.is_alive()

    def _attack(self, attacker, defender):
        hit = self.strategy.choose_hit(attacker) if attacker is self.hero else attacker.roll_damage()
        result = defender.receive_hit(hit.damage)
        print(f"{attacker.name} наносит {result.amount} урона {defender.name}. "
              f"Здоровье цели: {defender.health}")
