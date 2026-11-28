class LegacyLogger:
    """Старый интерфейс: метод write_line."""
    def write_line(self, text):
        print("[LEGACY]", text)

# Adapter: предоставляет ожидаемый методом log интерфейс старого класса
class LoggerAdapter:
    def __init__(self, legacy_logger):
        self.legacy_logger = legacy_logger

    def log(self, message):
        self.legacy_logger.write_line(message)
