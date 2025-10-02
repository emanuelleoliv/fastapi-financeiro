class AccountService:
    def __init__(self, store):
        self.store = store

    def deposit(self, destination: str, amount: int) -> dict:
        bal = self.store.get_balance(destination) or 0
        new_bal = bal + amount
        self.store.set_balance(destination, new_bal)
        return {"destination": {"id": destination, "balance": new_bal}}

    def withdraw(self, origin: str, amount: int) -> dict | None:
        bal = self.store.get_balance(origin)
        if bal is None or bal < amount:
            return None
        new_bal = bal - amount
        self.store.set_balance(origin, new_bal)
        return {"origin": {"id": origin, "balance": new_bal}}

    def transfer(self, origin: str, destination: str, amount: int) -> dict | None:
        w = self.withdraw(origin, amount)
        if w is None:
            return None
        d = self.deposit(destination, amount)
        return {"origin": w["origin"], "destination": d["destination"]}


