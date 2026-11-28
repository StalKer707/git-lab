from enum import Enum

class Achievement(Enum):
    FIRST_BLOOD = ("first-blood", "Первая кровь")
    VETERAN = ("veteran", "Ветеран")
    DRAGON_SLAYER = ("dragon-slayer", "Победитель дракона")

# Observer: наблюдатель получает уведомление о событии боя
class AchievementObserver:
    def __init__(self):
        self.unlocked = set()

    def unlock(self, achievement):
        if achievement not in self.unlocked:
            self.unlocked.add(achievement)
            print(f"🏆 Достижение получено: {achievement.value[1]}")

    def on_battle_finished(self, hero, enemy, victory):
        if victory:
            self.unlock(Achievement.FIRST_BLOOD)
            if hero.level >= 5:
                self.unlock(Achievement.VETERAN)
            if "дракон" in enemy.name.lower():
                self.unlock(Achievement.DRAGON_SLAYER)
