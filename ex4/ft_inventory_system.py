import sys

if __name__ == "__main__":
    inventory = {}
    i = 1
    while i < len(sys.argv):
        try:
            items = sys.argv[i].split(':')
            if len(items) != 2:
                print(f"Error - invalid parameter ’{items[0]}’")
            elif items[0] in inventory:
                print(f"Redundant item ’{items[0]}’ - discarding")
            else:
                quantity = int(items[1])
                inventory[items[0]] = quantity
        except ValueError as error:
            print(f"Quantity error for ’{items[0]}’: {error}")
        i += 1

    keys = list(inventory.keys())
    values = list(inventory.values())
    total_quantity = sum(values)
    len_inventory = len(inventory)
    print(f"Got inventory: {inventory}")
    print(f"Item list: {keys}")
    print(f"Total quantity of the {len_inventory} items: {total_quantity}")
    i = 0
    if len_inventory != 0:
        min = max = values[0]
        min_index = max_index = 0
        while i < len_inventory:
            item = keys[i]
            quantity = inventory[item]
            if quantity < min:
                min = quantity
                min_index = i
            if quantity > max:
                max = quantity
                max_index = i
            try:
                percentage = (quantity / total_quantity) * 100
            except ZeroDivisionError:
                percentage = 0
            print(f"Item {item} represents {round(percentage, 1)}%")
            i += 1
        print(f"Item most abundant: {keys[max_index]} ", end="")
        print(f"with quantity {values[max_index]}")
        print(f"Item least abundant: {keys[min_index]} ", end="")
        print(f"with quantity {values[min_index]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
