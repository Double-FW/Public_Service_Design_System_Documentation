"""Replay the two sprint imports using captured fixture observations."""
import json
from pathlib import Path

directory = Path(__file__).parent
evidence = json.loads((directory / "observations.json").read_text())
tickets = {}
history = {}
key = "CHARITY-01/KBD-01/draft-web"


def ingest(build):
    observation = evidence["builds"][build]["declined"]
    ticket = tickets.setdefault(key, {"owner": "Supplier product manager", "mobile_keyboard": "untested"})
    ticket["current_build"] = build
    ticket["supplier_save"] = "pass" if observation["save_count"] == 1 else "review"
    ticket["buyer_recovery"] = "pass" if observation["recovered"] else "fail"
    ticket["action"] = "Test mobile keyboard" if observation["recovered"] else "Fix return link, retest recovery and test mobile keyboard"
    history.setdefault(build, dict(ticket))
    if history[build] != ticket:
        raise ValueError("Conflicting evidence for an existing build")


ingest("A")
snapshot = dict(history["A"])
ingest("B")
ingest("B")
assert len(tickets) == 1 and history["A"] == snapshot
assert history["A"]["buyer_recovery"] == "pass" and history["B"]["buyer_recovery"] == "fail"
print(json.dumps({"ticket_key": key, "tickets_after_three_imports": len(tickets), "history": history}, indent=2))
