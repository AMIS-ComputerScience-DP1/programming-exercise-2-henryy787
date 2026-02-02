# PART 1 - Swap labels
label_1 = "Poison"
label_2 = "Health Potion"

temp = label_1
label_1 = label_2
label_2 = temp

print("Label 1:", label_1)
print("Label 2:", label_2)

# PART 2 - Shopping
gold = 50.0
inventory_count = 5

print("Gold before:", gold)
print("Inventory before:", inventory_count)

gold = gold - 15.5
inventory_count = inventory_count + 1

print("Gold after:", gold)
print("Inventory after:", inventory_count)

# PART 3 - Magic Gate
magic_level = 12
gate_key = True

can_pass = magic_level > 10 and gate_key

print("Can pass gate:", can_pass)

# PART 4 - Riddle
mystery_number = 743
result = mystery_number % 2

print("Riddle result:", result)

if result == 0:
    print("The number is Even")
else:
    print("The number is Odd")