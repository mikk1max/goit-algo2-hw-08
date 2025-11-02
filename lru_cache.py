from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        """
        Ініціалізація кешу з заданою ємністю.

        :param capacity: Максимальна кількість елементів у кеші.
        """
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        """
        Отримує значення за ключем з кешу.
        Якщо ключ існує, він позначається як "нещодавно використаний".

        :param key: Ключ
        :return: Значення, якщо воно є в кеші, інакше -1
        """
        if key not in self.cache:
            return -1
        else:
            # Переміщуємо елемент в кінець, позначаючи його як "нещодавно використаний"
            self.cache.move_to_end(key)
            return self.cache[key]

    def put(self, key, value):
        """
        Додає або оновлює пару ключ-значення у кеші.
        Якщо кеш переповнений, видаляє найстаріший елемент.

        :param key: Ключ
        :param value: Значення
        """
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
