import time
from collections import deque
from typing import Dict


class SlidingWindowRateLimiter:
    """
    Реалізує обмежувач частоти запитів за алгоритмом "ковзного вікна".

    Зберігає історію запитів (timestamps) для кожного користувача у deque.
    """

    def __init__(self, window_size: int = 10, max_requests: int = 1):
        """
        Ініціалізація обмежувача.

        :param window_size: Розмір вікна в секундах (наприклад, 10).
        :param max_requests: Максимальна кількість запитів у вікні (наприклад, 1).
        """
        self.window_size = window_size
        self.max_requests = max_requests
        self.user_requests: Dict[str, deque] = {}

    def _cleanup_window(self, user_id: str, current_time: float) -> None:
        """
        Прибирає застарілі часові мітки з вікна користувача.
        """
        if user_id not in self.user_requests:
            return

        user_deque = self.user_requests[user_id]
        window_start = current_time - self.window_size

        while user_deque and user_deque[0] <= window_start:
            user_deque.popleft()

        if not user_deque:
            del self.user_requests[user_id]

    def can_send_message(self, user_id: str) -> bool:
        """
        Перевіряє, чи може користувач відправити повідомлення.
        """
        current_time = time.time()
        self._cleanup_window(user_id, current_time)

        if user_id not in self.user_requests:
            return True

        return len(self.user_requests[user_id]) < self.max_requests

    def record_message(self, user_id: str) -> bool:
        """
        Реєструє нове повідомлення, якщо це дозволено.
        """
        if self.can_send_message(user_id):
            current_time = time.time()

            if user_id not in self.user_requests:
                self.user_requests[user_id] = deque()

            self.user_requests[user_id].append(current_time)
            return True
        else:
            return False

    def time_until_next_allowed(self, user_id: str) -> float:
        """
        Розраховує час очікування до наступного дозволеного повідомлення.
        """
        current_time = time.time()
        self._cleanup_window(user_id, current_time)

        if (
            user_id not in self.user_requests
            or len(self.user_requests[user_id]) < self.max_requests
        ):
            return 0.0

        oldest_request_time = self.user_requests[user_id][0]
        expiry_time = oldest_request_time + self.window_size
        time_to_wait = expiry_time - current_time

        return max(0.0, time_to_wait)
