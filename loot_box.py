import random


def open_box():
    gold = random.randint(20, 100)

    possible_items = ["Potion", "Scroll", "Gem"]
    item = random.choice(possible_items)

    return gold, item


if __name__ == "__main__":
    print(open_box())
