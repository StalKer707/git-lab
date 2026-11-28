from ..hero.hero import Hero
from ..tactic.strategy import AggressiveStrategy, CarefulStrategy, BalancedStrategy
from ..progress.observer import AchievementObserver
from ..combat.battle import Battle
from ..storage.repository import FileHeroRepository, CachingHeroRepository
from ..adapter.legacy_log_adapter import LegacyLogger, LoggerAdapter
from ..world.locations import Forest, HauntedMansion

# Facade: скрывает создание объектов и координацию подсистем за простым интерфейсом
class GameFacade:
    def __init__(self):
        self.logger = LoggerAdapter(LegacyLogger())
        self.repository = CachingHeroRepository(FileHeroRepository())
        self.achievements = AchievementObserver()
        self.hero = None

    def new_game(self, name):
        self.hero = (Hero.Builder().set_name(name).set_health(110)
                     .set_damage(16).set_armor(0.2).build())
        self.logger.log(f"Герой {name} создан")
        return self.hero

    def expedition(self, location_name="forest", strategy_name="balanced"):
        if self.hero is None:
            raise RuntimeError("Сначала создайте героя")
        locations = {"forest": Forest(), "mansion": HauntedMansion()}
        strategies = {"aggressive": AggressiveStrategy(),
                      "careful": CarefulStrategy(),
                      "balanced": BalancedStrategy()}
        location = locations[location_name]
        strategy = strategies[strategy_name]
        self.hero.rest()
        enemy = location.create_enemy()
        self.logger.log(f"Экспедиция: {location.name}; тактика: {strategy_name}")
        return Battle(self.hero, enemy, strategy, [self.achievements]).run()

    def save(self):
        if self.hero is None:
            raise RuntimeError("Нет героя для сохранения")
        self.repository.save(self.hero)
        self.logger.log("Игра сохранена")

    def load_saved_data(self):
        return self.repository.load()

    def load(self):
        data = self.repository.load()
        if data is None:
            return False
        self.hero = (Hero.Builder()
                     .set_name(data["name"])
                     .set_health(data["max_health"])
                     .set_damage(data["damage"])
                     .set_armor(data["armor"])
                     .set_gold(data["gold"])
                     .set_level(data["level"])
                     .build())
        self.hero._health = min(data["health"], self.hero.max_health)
        self.logger.log("Игра загружена из сохранения")
        return True
