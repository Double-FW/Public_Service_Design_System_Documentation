"""Smoke-test representative retrieval routes from the published entry points."""
import json
import re
from pathlib import Path

README = Path("README.md")
AGENTS = Path("AGENTS.md")


def links(body):
    return dict(re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body))


def follow(page, label, body=None):
    target = links(page.read_text() if body is None else body)[label]
    name, _, anchor = target.partition("#")
    dest = page.parent / name if name else page
    content = dest.read_text()
    if anchor:
        for heading in re.finditer(r"^(#{1,6}) (.+)$", content, re.M):
            slug = re.sub(r"[^\w -]", "", heading[2].lower()).replace(" ", "-")
            if slug == anchor:
                rest = content[heading.end():]
                return dest, re.split(r"^#{1," + str(len(heading[1])) + r"} ", rest, maxsplit=1, flags=re.M)[0]
        marker = f'<a id="{anchor}"></a>'
        if marker not in content:
            raise ValueError(f"Missing anchor {target} from {page}")
        content = content.split(marker, 1)[1].splitlines()[0]
    return dest, content


def check(condition, message):
    if not condition:
        raise ValueError(message)


_, raw = follow(README, "repository identifier register")
records = {row["id"]: row for row in json.loads(raw)["records"]}
_, raw = follow(AGENTS, "reminder decision")
decision = next(row for row in json.loads(raw)["records"] if row["id"] == "psds-optional-draft-reminder")
req = records["PSDS-REQ-0002"]
test = records["PSDS-TEST-0002"]
check(req["id"] in decision["requirement_ids"] and req["decision_id"] == decision["id"], "Decision link")
check(test["verifies"] == req["id"], "Recovery test relationship")
source, procedure = follow(AGENTS, "draft recovery procedure")
check(str(source) == test["path"] and links(AGENTS.read_text())["draft recovery procedure"].endswith("#" + test["anchor"]), "Recovery source")
check(req["id"] in procedure and "fictional draft" in procedure, "Recovery procedure")
_, raw = follow(AGENTS, "pilot observations")
builds = json.loads(raw)["builds"]
check(builds["A"]["declined"]["recovered"] is True and builds["B"]["declined"]["recovered"] is False, "Pilot results")

directory, entries = follow(README, "component contract directory")
guide, contract = follow(directory, "Accordion", entries)
cited = [key for key in links(contract) if key.startswith("PSDS-TEST-")]
check(bool(cited), "Accordion contract has no test links")
for key in cited:
    dest, row = follow(guide, key, contract)
    check(dest.resolve() == Path(records[key]["path"]).resolve() and key in row, f"Incorrect target for {key}")

for page in (README, AGENTS):
    for label, expected in (("Font size and family", "PSDS-DOC-"), ("Colour", "PSDS-DOC-")):
        file, section = follow(page, label)
        doc = next(r for r in records.values() if r["path"] == str(file) and r["id"].startswith(expected))
        check(doc["id"] in file.read_text() and bool(section.strip()), f"Empty brand route from {page}")
        anchor = {"Colour": "map-the-brand-palette-to-roles", "Font size and family": "choose-the-family-and-fallback"}[label]
        check(links(page.read_text())[label].endswith("#" + anchor), f"Incorrect {label} section")
