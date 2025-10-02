from threading import Lock

class InMemoryStore:
    def __init__(self):
        self._balances: dict[str, int] = {}
        self._lock = Lock()

    def reset(self) -> None:
        with self._lock:
            self._balances.clear()

    def get_balance(self, account_id: str) -> int | None:
        return self._balances.get(account_id)

    def set_balance(self, account_id: str, amount: int) -> None:
        with self._lock:
            # corrigido: _balances (plural)
            self._balances[account_id] = amount
 