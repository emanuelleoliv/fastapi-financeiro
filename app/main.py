from fastapi import FastAPI, Response
from fastapi.responses import PlainTextResponse
from typing import cast
from app.storage import InMemoryStore
from app.service import AccountService
from app.schemas import EventPayload, Deposit, Withdraw, Transfer

app = FastAPI()
store = InMemoryStore()
svc = AccountService(store)


@app.post("/reset")
def reset():
    store.reset()
    return PlainTextResponse("OK", status_code=200)


@app.get("/balance", response_class=PlainTextResponse)
def balance(account_id: str):
    bal = store.get_balance(account_id)
    if bal is None:
        return PlainTextResponse("0", status_code=404)
    return PlainTextResponse(str(bal), status_code=200)


@app.post("/event", status_code=201)
def event(payload: EventPayload):
    if payload.type == "deposit":
        p = cast(Deposit, payload)
        return svc.deposit(p.destination, p.amount)

    if payload.type == "withdraw":
        p = cast(Withdraw, payload)
        res = svc.withdraw(p.origin, p.amount)
        if res is None:
            return PlainTextResponse("0", status_code=404)
        return res

    if payload.type == "transfer":
        p = cast(Transfer, payload)
        res = svc.transfer(p.origin, p.destination, p.amount)
        if res is None:
            return PlainTextResponse("0", status_code=404)
        return res





