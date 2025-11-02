from lru_cache import LRUCache


def range_sum_no_cache(array, left, right):
    return sum(array[left : right + 1])


def update_no_cache(array, index, value):
    array[index] = value


def range_sum_with_cache(array, left, right, cache: LRUCache):
    """
    Обчислює суму елементів, використовуючи LRU-кеш.
    Ключем кешу є кортеж (left, right).
    """
    key = (left, right)

    result = cache.get(key)

    if result != -1:
        return result
    else:
        result = sum(array[left : right + 1])
        cache.put(key, result)
        return result


def update_with_cache(array, index, value, cache: LRUCache):
    """
    Оновлює елемент масиву та інвалідує (видаляє)
    всі кешовані діапазони, що містять цей індекс.
    """
    array[index] = value

    keys_to_invalidate = []

    for l, r in cache.cache.keys():
        if l <= index <= r:
            keys_to_invalidate.append((l, r))

    for key in keys_to_invalidate:
        if key in cache.cache:
            del cache.cache[key]
