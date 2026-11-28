import sys
from pathlib import Path
from tempfile import TemporaryDirectory

# Позволяет запускать файл напрямую через кнопку Play в VS Code или python demo.py
if __package__ is None or __package__ == "":
    project_root = Path(__file__).resolve().parent.parent.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    from labs.lab3.console_view import ConsoleView
    from labs.lab3.core.dice import Dice
    from labs.lab3.combat.outcome import Outcome
    from labs.lab3.defense.damage import Damage
    from labs.lab3.defense.armor_handler import ArmorHandler
    from labs.lab3.defense.barrier_handler import BarrierHandler
    from labs.lab3.defense.evasion_handler import EvasionHandler
    from labs.lab3.enemy.goblin import Goblin
    from labs.lab3.enemy.dragon import Dragon
    from labs.lab3.enemy.legendary_enemy import LegendaryEnemy
    from labs.lab3.enemy.windfury_enemy import WindfuryEnemy
    from labs.lab3.enemy.armored_enemy import ArmoredEnemy
    from labs.lab3.enemy.haunted_weapon import HauntedWeapon
    from labs.lab3.hero.hero import Hero
    from labs.lab3.hero.hero_class import HeroClass
    from labs.lab3.item.default_catalog import create_default_catalog, ELVEN_BOW
    from labs.lab3.tactic.balanced_tactic import BalancedTactic
    from labs.lab3.tactic.aggressive_tactic import AggressiveTactic
    from labs.lab3.tactic.cautious_tactic import CautiousTactic
    from labs.lab3.world.crypt import Crypt
    from labs.lab3.world.forest import Forest
    from labs.lab3.world.haunted_manor import HauntedManor
    from labs.lab3.event.game_event import GameEvent
    from labs.lab3.event.game_event_type import GameEventType
    from labs.lab3.event.game_event_publisher import GameEventPublisher
    from labs.lab3.progress.achievement_tracker import AchievementTracker
    from labs.lab3.progress.expedition_journal import ExpeditionJournal
    from labs.lab3.storage.file_hero_repository import FileHeroRepository
    from labs.lab3.storage.caching_hero_repository import CachingHeroRepository
    from labs.lab3.game.game_facade import GameFacade
else:
    from .console_view import ConsoleView
    from .core.dice import Dice
    from .combat.outcome import Outcome
    from .defense.damage import Damage
    from .defense.armor_handler import ArmorHandler
    from .defense.barrier_handler import BarrierHandler
    from .defense.evasion_handler import EvasionHandler
    from .enemy.goblin import Goblin
    from .enemy.dragon import Dragon
    from .enemy.legendary_enemy import LegendaryEnemy
    from .enemy.windfury_enemy import WindfuryEnemy
    from .enemy.armored_enemy import ArmoredEnemy
    from .enemy.haunted_weapon import HauntedWeapon
    from .hero.hero import Hero
    from .hero.hero_class import HeroClass
    from .item.default_catalog import create_default_catalog, ELVEN_BOW
    from .tactic.balanced_tactic import BalancedTactic
    from .tactic.aggressive_tactic import AggressiveTactic
    from .tactic.cautious_tactic import CautiousTactic
    from .world.crypt import Crypt
    from .world.forest import Forest
    from .world.haunted_manor import HauntedManor
    from .event.game_event import GameEvent
    from .event.game_event_type import GameEventType
    from .event.game_event_publisher import GameEventPublisher
    from .progress.achievement_tracker import AchievementTracker
    from .progress.expedition_journal import ExpeditionJournal
    from .storage.file_hero_repository import FileHeroRepository
    from .storage.caching_hero_repository import CachingHeroRepository
    from .game.game_facade import GameFacade

VIEW = ConsoleView()


def new_hero(name, hero_class, level, catalog):
    return (
        Hero.Builder()
        .set_name(name)
        .set_hero_class(hero_class)
        .set_starter_kit(hero_class.starter_kit(catalog))
        .set_level(level)
        .build()
    )


def print_hits(title, chain, count):
    results = []
    for _ in range(count):
        damage = Damage(30)
        chain.handle(damage)
        if damage.evaded:
            results.append("уклонение")
        elif damage.absorbed:
            results.append(f"поглощено {damage.absorbed}, прошло {damage.amount}")
        else:
            results.append(f"прошло {damage.amount}")
    print(title + ": " + "; ".join(results))


class EventPrinter:
    def on_event(self, event):
        print(f"Событие {event.type.name}: герой {event.hero.name}")


def main():
    catalog = create_default_catalog()
    dice = Dice()
    print("===== Цепочка обязанностей =====")
    print_hits("Броня 30%", ArmorHandler(0.3), 2)
    chain = ArmorHandler(0.3)
    chain.set_next(BarrierHandler(30))
    print_hits("Броня 30% -> барьер 30", chain, 3)
    dice.reseed(3)
    chain = EvasionHandler(0.5)
    chain.set_next(ArmorHandler(0.3)).set_next(BarrierHandler(30))
    print_hits("Уклонение 50% -> броня 30% -> барьер 30", chain, 3)

    print("\n===== Стратегия =====")
    for tactic in (BalancedTactic(), AggressiveTactic(), CautiousTactic()):
        mage = new_hero("Мерлин", HeroClass.MAGE, 2, catalog)
        report = Crypt(catalog).explore(mage, 9, tactic)
        result = "победа" if report.battle.outcome == Outcome.VICTORY else "поражение"
        print(
            f"{tactic.display_name}: {result}, раундов {report.battle.events[-1].round}, "
            f"у героя осталось {mage.health}/{mage.max_health} здоровья"
        )

    print("\n===== Декоратор =====")
    for enemy in (
        Goblin(),
        LegendaryEnemy(Goblin()),
        WindfuryEnemy(Goblin()),
        LegendaryEnemy(WindfuryEnemy(Goblin())),
        ArmoredEnemy(Goblin()),
        ArmoredEnemy(LegendaryEnemy(WindfuryEnemy(Dragon()))),
    ):
        dice.reseed(5)
        hits = ", ".join(str(enemy.roll_damage().damage) for _ in range(3))
        damage = enemy.receive_hit(20)
        print(
            f"{enemy.name}: удары {hits}, награда {enemy.experience_reward} опыта; "
            f"входящий урон 20 -> {damage.amount}, здоровье {enemy.health}/{enemy.max_health}"
        )

    print("\n===== Адаптер =====")
    bow = catalog.create_weapon(ELVEN_BOW)
    enemy = HauntedWeapon(bow)
    print("Предмет: " + VIEW.describe(bow))
    print(f"Враг:    {enemy.name} ({enemy.max_health} здоровья, награда {enemy.experience_reward} опыта)")
    manor = HauntedManor(catalog)
    ranger = new_hero("Леголас", HeroClass.RANGER, 2, catalog)
    VIEW.print_report(manor.explore(ranger, 55, CautiousTactic()), manor.display_name)

    print("\n===== Наблюдатель =====")
    events = GameEventPublisher()
    journal = ExpeditionJournal()
    events.subscribe(GameEventType.VICTORY, AchievementTracker())
    events.subscribe(GameEventType.VICTORY, journal)
    events.subscribe(GameEventType.DEFEAT, journal)
    events.subscribe(GameEventType.VICTORY, EventPrinter())
    warrior = new_hero("Артур", HeroClass.WARRIOR, 1, catalog)
    report = Forest(catalog).explore(warrior, 7)
    result = GameEventType.VICTORY if report.battle.outcome == Outcome.VICTORY else GameEventType.DEFEAT
    events.publish(GameEvent(result, warrior, report))
    print("Достижения героя: " + ", ".join(a.display_name for a in warrior.achievements))
    print("Записей в журнале: " + str(len(journal.get_entries(warrior.name))))

    with TemporaryDirectory() as directory:
        print("\n===== Заместитель =====")
        save_file = Path(directory) / "heroes.json"
        file = FileHeroRepository(save_file, catalog)
        file.save(warrior)
        print("Содержимое файла:")
        print(save_file.read_text(encoding="utf-8"), end="")
        print(
            "Без заместителя два поиска дают один и тот же объект:",
            file.find_by_name("Артур") is file.find_by_name("Артур"),
        )
        cached = CachingHeroRepository(file)
        hero = cached.find_by_name("Артур")
        print("С заместителем два поиска дают один и тот же объект:", hero is cached.find_by_name("Артур"))
        hero.add_gold(100)
        cached.save(hero)
        print("После сохранения через заместитель золото героя в файле:", file.find_by_name("Артур").gold)

        print("\n===== Фасад =====")
        game = GameFacade(Path(directory) / "game.json")
        game.create_hero("Гэндальф", "mage")
        dice.reseed(11)
        report = game.explore("Гэндальф", "forest", "cautious")
        print(
            "Экспедиция через фасад: "
            + VIEW.summarize(
                report,
                game.get_location(report.location_code).display_name,
                game.get_tactic(report.tactic_code).display_name,
            )
        )
        VIEW.print_hero(game.get_hero("Гэндальф"))


if __name__ == "__main__":
    main()
