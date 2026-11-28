import json
from pathlib import Path

class HeroRepository:
    def save(self, hero): raise NotImplementedError
    def load(self): raise NotImplementedError

class FileHeroRepository(HeroRepository):
    def __init__(self, path="hero_save.json"):
        self.path = Path(path)

    def save(self, hero):
        data = {"name": hero.name, "health": hero.health, "max_health": hero.max_health,
                "damage": hero.damage, "armor": hero.armor, "gold": hero.gold, "level": hero.level}
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def load(self):
        if not self.path.exists():
            return None
        return json.loads(self.path.read_text(encoding="utf-8"))

# Proxy: кэширует загруженное сохранение и не читает файл повторно без необходимости
class CachingHeroRepository(HeroRepository):
    def __init__(self, repository):
        self.repository = repository
        self._cache = None
        self._loaded = False

    def save(self, hero):
        self.repository.save(hero)
        self._cache = None
        self._loaded = False

    def load(self):
        if not self._loaded:
            self._cache = self.repository.load()
            self._loaded = True
        return self._cache
