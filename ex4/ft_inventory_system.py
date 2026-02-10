import sys


def stoi(number_str: str) -> int:
    total = 0

    num_dict = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
        '5': 5, '6': 6, '7': 7, '8': 8, '9': 9
    }

    for char in number_str:
        total = total * 10
        total = total + num_dict[char]

    return total


def parse_inventory(args: str) -> dict:
    inventory = dict()
    for arg in args:
        key = ""
        value = ""
        is_value = False
        for char in arg:
            if char == ':':
                is_value = True
                continue
            else:
                if is_value:
                    value += char
                else:
                    key += char
        if key and value:
            inventory[key] = stoi(value)

    return inventory


def found_most_or_least_abundant_key(inventory: dict, flag: str) -> str:
    target_key = ''
    target_value = 0
    for key in inventory:
        target_key = key
        target_value = inventory[key]
        break

    for key in inventory:
        if inventory[key] > target_value and flag == "most":
            target_value = inventory[key]
            target_key = key
        elif inventory[key] < target_value and flag == "least":
            target_value = inventory[key]
            target_key = key
    return target_key


def classify_items(inventory: dict) -> dict:
    categories = {
        "Scarce": {},
        "Moderaete": {},
        "Abundant": {}
    }

    for key, count in inventory.items():
        if count <= 4:
            categories["Scarce"][key] = count
        elif 5 <= count <= 9:
            categories["Moderaete"][key] = count
        else:
            categories["Abundant"][key] = count

    return categories


def check_need_restock(inventory: dict) -> list:
    need_restock = dict()
    for key, count in inventory.items():
        if count <= 1:
            need_restock[key] = count

    return need_restock


def get_dict_keys(inventory: str) -> str:
    output = "["
    is_first = True
    for key in inventory:
        if is_first:
            is_first = False
        else:
            output += ", "
        output += "'" + key + "'"
    output += "]"

    return output


def get_dict_value(inventory: dict) -> str:
    output = "["
    is_first = True
    for count in inventory.values():
        if is_first:
            is_first = False
        else:
            output += ", "
        output += f"{count}"
    output += "]"
    return output


if __name__ == "__main__":
    args = sys.argv[1:]
    inventory = dict()
    inventory = parse_inventory(args)

    print("=== Inventory System Analysis ===")
    total_items = inventory.values()
    items_count = 0
    for items in total_items:
        items_count += items
    print("Total items in inventory:", items_count)
    print("Unique item types:", len(inventory))
    print()

    print("=== Current Inventory ===")
    for key, count in inventory.items():
        unit_label = "unit" if count == 1 else "units"
        print(f"{key}: {count} {unit_label} "
              f"({count / items_count * 100:.1f}%)")
    print()

    print("=== Inventory Statistics ===")
    most_value_key = found_most_or_least_abundant_key(inventory, "most")
    least_value_key = found_most_or_least_abundant_key(inventory, "least")
    unit_label = "units" if inventory[most_value_key] > 1 else "unit"
    print(f"Most abundant: {most_value_key} "
          f"({inventory[most_value_key]} {unit_label})")
    unit_label = "units" if inventory[least_value_key] > 1 else "unit"
    print(f"Least abundant: {least_value_key} "
          f"({inventory[least_value_key]} {unit_label})")
    print()

    print("=== Item Categories ===")
    moderaete = classify_items(inventory)["Moderaete"]
    scarce = classify_items(inventory)["Scarce"]
    print("Moderate:", moderaete)
    print("Scarce:", scarce)
    print()

    print("=== Management Suggestions ===")
    need_restock = check_need_restock(inventory).keys()
    print(f"Restock needed: {get_dict_keys(need_restock)}")
    print()

    print("=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {get_dict_keys(inventory)}")
    print(f"Dictionary values: {get_dict_value(inventory)}")
    is_exist = True if 0 < inventory.get('sword', 0) else False
    print(f"Sample lookup - 'sword' in inventory: {is_exist}")
