ЛАБОРАТОРНАЯ РАБОТА №4 — Python

Требования: Python 3.10+, сторонние библиотеки не нужны.

Запускать команды из корня распакованного проекта:

  python -m labs.lab3.main
  python -m labs.lab3.demo

Реализованные паттерны:
1. Decorator — labs/lab3/enemy/enemies.py: StrongEnemy, ArmoredEnemy, DoubleStrikeEnemy.
2. Proxy — labs/lab3/storage/repository.py: CachingHeroRepository.
3. Adapter — labs/lab3/adapter/legacy_log_adapter.py: LoggerAdapter.
4. Facade — labs/lab3/game/facade.py: GameFacade.
5. Strategy — labs/lab3/tactic/strategy.py: AggressiveStrategy, CarefulStrategy, BalancedStrategy.
6. Observer — labs/lab3/progress/observer.py: AchievementObserver.
7. Chain of Responsibility — labs/lab3/defense/handlers.py: ArmorHandler, ShieldHandler.

Примечание:
Это самостоятельная готовая реализация по требованиям лабораторной в требуемом пакете
labs/lab3. Если у вас уже есть собственный проект ЛР3, перед сдачей проверьте соответствие
его исходной структуре и перенесите необходимые изменения, не удаляя свои классы без проверки.
