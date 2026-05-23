import json

def load_sop():

    with open("data/sop.json", "r", encoding="utf-8") as file:
        return json.load(file)