import math

items = int(input("Enter total number of items: "))
capacity = int(input("Enter box capacity: "))

boxes = math.ceil(items / capacity)

print("Minimum boxes required:", boxes)
