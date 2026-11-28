from .game.facade import GameFacade

def main():
    game = GameFacade()
    print("=== RPG: Лабораторная работа №4 ===")
    saved = game.load_saved_data()
    if saved and input("Найдено сохранение. Загрузить? (y/n): ").strip().lower() == "y":
        game.load()
    else:
        name = input("Имя героя: ").strip() or "Блэк"
        game.new_game(name)

    print("Локации: forest — Тёмный лес; mansion — Проклятый особняк")
    location = input("Выбери локацию (forest/mansion): ").strip().lower() or "forest"
    print("Тактики: aggressive — агрессивная; careful — осторожная; balanced — обычная")
    strategy = input("Выбери тактику: ").strip().lower() or "balanced"

    try:
        game.expedition(location, strategy)
        game.save()
        print("Сохранение создано: hero_save.json")
        print("Достижения:", [a.value[1] for a in game.achievements.unlocked])
    except KeyError:
        print("Неверно указана локация или тактика.")

if __name__ == "__main__":
    main()
