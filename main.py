import random
import time

from lru_cache import LRUCache
from task_01 import (
    range_sum_no_cache,
    update_no_cache,
    range_sum_with_cache,
    update_with_cache,
)

from task_02 import SlidingWindowRateLimiter


def run_task1_test():
    def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
        hot = [
            (random.randint(0, n // 2), random.randint(n // 2, n - 1))
            for _ in range(hot_pool)
        ]
        queries = []
        for _ in range(q):
            if random.random() < p_update:
                idx = random.randint(0, n - 1)
                val = random.randint(1, 100)
                queries.append(("Update", idx, val))
            else:
                if random.random() < p_hot:
                    left, right = random.choice(hot)
                else:
                    left = random.randint(0, n - 1)
                    right = random.randint(left, n - 1)
                queries.append(("Range", left, right))
        return queries

    # Параметри симуляції
    N = 100_000  # Розмір масиву
    Q = 50_000  # Кількість запитів
    K = 1_000  # Ємність кешу

    print("--- Завдання 1: Тестування LRU-кешу ---")
    print(f"Генерація {N} елементів та {Q} запитів...")
    array_base = [random.randint(1, 100) for _ in range(N)]
    queries = make_queries(N, Q)
    print("Генерацію завершено.")

    print("\nТестування БЕЗ кешу...")
    array_no_cache = list(array_base)

    start_time_no_cache = time.time()

    for query in queries:
        q_type = query[0]
        if q_type == "Update":
            _, index, value = query
            update_no_cache(array_no_cache, index, value)
        elif q_type == "Range":
            _, left, right = query
            range_sum_no_cache(array_no_cache, left, right)

    end_time_no_cache = time.time()
    time_no_cache = end_time_no_cache - start_time_no_cache

    print(f"Тестування З LRU-кешем (K={K})...")
    array_with_cache = list(array_base)
    lru_cache = LRUCache(capacity=K)

    start_time_cache = time.time()

    for query in queries:
        q_type = query[0]
        if q_type == "Update":
            _, index, value = query
            update_with_cache(array_with_cache, index, value, lru_cache)
        elif q_type == "Range":
            _, left, right = query
            range_sum_with_cache(array_with_cache, left, right, lru_cache)

    end_time_cache = time.time()
    time_with_cache = end_time_cache - start_time_cache

    print("\n--- Результати тестування (Завдання 1) ---")
    print(f"Без кешу : {time_no_cache:7.2f} c")
    print(f"LRU-кеш  : {time_with_cache:7.2f} c")

    if time_with_cache > 0:
        speedup = time_no_cache / time_with_cache
        print(f"(прискорення ×{speedup:.1f})")
    else:
        print("(Не вдалося розрахувати прискорення)")


def run_task2_test():
    """Запускає демонстрацію Rate Limiter (Завдання 2)."""

    print("\n\n--- Завдання 2: Тестування Rate Limiter ---")

    limiter = SlidingWindowRateLimiter(window_size=10, max_requests=1)

    print("\n=== Симуляція потоку повідомлень ===")
    for message_id in range(1, 11):
        user_id = str(message_id % 5 + 1)

        result = limiter.record_message(user_id)
        wait_time_str = ""
        if not result:
            wait_time = limiter.time_until_next_allowed(user_id)
            wait_time_str = f"× (очікування {wait_time:.1f}с)"

        print(
            f"Повідомлення {message_id:2d} | Користувач {user_id} | "
            f"{'✓' if result else wait_time_str}"
        )

        time.sleep(random.uniform(0.1, 1.0))

    print("\nОчікуємо 4 секунди...")
    time.sleep(4)

    print("\n=== Нова серія повідомлень після очікування ===")
    for message_id in range(11, 21):
        user_id = str(message_id % 5 + 1)

        result = limiter.record_message(user_id)
        wait_time_str = ""
        if not result:
            wait_time = limiter.time_until_next_allowed(user_id)
            wait_time_str = f"× (очікування {wait_time:.1f}с)"

        print(
            f"Повідомлення {message_id:2d} | Користувач {user_id} | "
            f"{'✓' if result else wait_time_str}"
        )

        time.sleep(random.uniform(0.1, 1.0))


if __name__ == "__main__":
    run_task1_test()
    run_task2_test()
