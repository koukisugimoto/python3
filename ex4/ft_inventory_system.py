import sys


def stoi(number_str: str) -> int:
    total = 0
    sign = 1
    start_index = 0

    if not number_str:
        return 0

    if number_str[0] == '-':
        sign = -1
        start_index = 1
    elif number_str[0] == '+':
        start_index = 1

    num_dict = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
        '5': 5, '6': 6, '7': 7, '8': 8, '9': 9
    }

    for i in range(start_index, len(number_str)):
        char = number_str[i]
        if char in num_dict:
            total = total * 10
            total = total + num_dict[char]
        else:
            break

    return total * sign


def parse_inventory(args: list) -> dict:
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
        if flag == "most":
            if inventory[key] > target_value:
                target_value = inventory[key]
                target_key = key
        elif flag == "least":
            if inventory[key] < target_value:
                target_value = inventory[key]
                target_key = key
    return target_key


def classify_items(inventory: dict) -> dict:
    categories = {
        "Scarce": {},
        "Moderate": {},
        "Abundant": {}
    }

    for key, count in inventory.items():
        if count <= 4:
            categories["Scarce"][key] = count
        elif 5 <= count <= 9:
            categories["Moderate"][key] = count
        else:
            categories["Abundant"][key] = count

    return categories


def check_need_restock(inventory: dict) -> dict:
    need_restock = dict()
    for key, count in inventory.items():
        if count <= 1:
            need_restock[key] = count

    return need_restock


def get_dict_keys(inventory_keys) -> str:
    output = "["
    is_first = True
    for key in inventory_keys:
        if is_first:
            is_first = False
        else:
            output += ", "
        output += "'" + str(key) + "'"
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
    if items_count > 0:
        for key, count in inventory.items():
            unit_label = "unit" if count == 1 else "units"
            print(f"{key}: {count} {unit_label} "
                  f"({count / items_count * 100:.1f}%)")
    else:
        print("No items in inventory.")
    print()

    if inventory:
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
        classified = classify_items(inventory)
        moderate = classified["Moderate"]
        scarce = classified["Scarce"]
        print("Moderate:", moderate)
        print("Scarce:", scarce)
        print()

        print("=== Management Suggestions ===")
        need_restock = check_need_restock(inventory).keys()
        print(f"Restock needed: {get_dict_keys(need_restock)}")
        print()

        print("=== Dictionary Properties Demo ===")
        print(f"Dictionary keys: {get_dict_keys(inventory.keys())}")
        print(f"Dictionary values: {get_dict_value(inventory)}")
        is_exist = True if 0 < inventory.get('sword', 0) else False
        print(f"Sample lookup - 'sword' in inventory: {is_exist}")
    else:
        print("Inventory is empty.")
