import time


class InMemoryRepo:
    def __init__(self):
        self.storage = {}
        self.last_saved_at = None

    def save(self, key: str, value: str): #Аннотации
        time.sleep(0.05)
        self.storage[key] = value
        self.last_saved_at = time.time()

    def get(self, key: str, default: str | None =None): #Аннотации
        return self.storage.get(key, default)

    def all(self):
        return self.storage