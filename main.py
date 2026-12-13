import json
import datetime
import loot_box


try:
    with open("save.json", "r", encoding="utf-8") as save_file:
        hero = json.load(save_file)
except FileNotFoundError:
    hero = {
        "gold": 0,
        "bag": [],
        "last_opened": ""
    }


gold_found, item_found = loot_box.open_box()

hero["gold"] = hero["gold"] + gold_found
hero["bag"].append(item_found)
hero["last_opened"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


with open("save.json", "w", encoding="utf-8") as save_file:
    json.dump(hero, save_file, indent=4)


print("Daily loot box opened!")
print("Gold found:", gold_found)
print("Item found:", item_found)
print("Total gold:", hero["gold"])
print("Bag:", hero["bag"])
print("Last opened:", hero["last_opened"])
