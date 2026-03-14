import json
import os

BASE = os.path.dirname(os.path.dirname(__file__))

RULE_FILE = os.path.join(BASE, "config", "rules.json")

with open(RULE_FILE) as f:
    RULES = json.load(f)


def evaluate_rules(workflow, data):

    rules = RULES.get(workflow, [])

    for rule in rules:

        condition = rule["condition"]
        action = rule["action"]

        if eval(condition, {}, data):
            return action

    return "reject"