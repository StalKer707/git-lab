from ..enemy.enemies import Enemy, HauntedWeapon, StrongEnemy, ArmoredEnemy, DoubleStrikeEnemy

class Location:
    def __init__(self, name):
        self.name = name
    def create_enemy(self):
        return Enemy()

class Forest(Location):
    def __init__(self):
        super().__init__("Тёмный лес")
    def create_enemy(self):
        enemy = Enemy("Лесной гоблин", 55, 9)
        # случайно комбинируем декораторы-модификаторы
        return StrongEnemy(ArmoredEnemy(enemy))

class HauntedMansion(Location):
    def __init__(self):
        super().__init__("Проклятый особняк")
    def create_enemy(self):
        return DoubleStrikeEnemy(HauntedWeapon())
