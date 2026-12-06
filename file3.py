from array import array

snack_box_1 = {"apple", "chips", "cookies", "apple"}
snack_box_2 = {"cookies", "pretzels", "banana", "chips"}

snack_box_1.add("banana")
print(snack_box_1)

common_snacks = snack_box_1.intersection(snack_box_2)

snack_counts = array("i", [3, 5, 2, 5])

snack_counts.insert(0, 4)
snack_counts.append(6)

count_of_five = snack_counts.count(5)
snack_counts.reverse()

print("Snack Box 1:", snack_box_1)
print("Snack Box 2:", snack_box_2)
print("Shared Snacks:", common_snacks)
print("Count of 5:", count_of_five)
print("Final Snack Counts:", snack_counts)