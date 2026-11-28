from .game.facade import GameFacade
from .enemy.enemies import Enemy, StrongEnemy, ArmoredEnemy, DoubleStrikeEnemy
from .adapter.legacy_log_adapter import LegacyLogger, LoggerAdapter
from .defense.damage import Damage
from .defense.handlers import ArmorHandler, ShieldHandler

def main():
    print("=== Демонстрация паттернов лабораторной №4 ===")

    print("\n1. Decorator: комбинируем усиления врага")
    enemy = DoubleStrikeEnemy(ArmoredEnemy(StrongEnemy(Enemy())))
    print("Враг:", enemy.name, "| его удар:", enemy.roll_damage().damage)

    print("\n2. Proxy: сохранение с кэшированием")
    game = GameFacade()
    hero = game.new_game("Demo")
    game.save()
    print("Данные сохранения:", game.load_saved_data())

    print("\n3. Adapter: старый логгер с новым интерфейсом")
    logger = LoggerAdapter(LegacyLogger())
    logger.log("Сообщение через адаптер")

    print("\n4. Facade + Strategy + Observer")
    game.expedition("mansion", "aggressive")

    print("\n5. Chain of Responsibility: броня и щит")
    damage = Damage(30)
    ArmorHandler(0.25, ShieldHandler(5)).handle(damage)
    print(f"Осталось урона: {damage.amount}; поглощено: {damage.absorbed}")

    print("\nДемонстрация завершена.")

if __name__ == "__main__":
    main()
