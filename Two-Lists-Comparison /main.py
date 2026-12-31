# Two Lists Comparison
# This program compares two lists of names and identifies:
# 1. All unique names from both lists.
# 2. Names that exist only in the first list.
# 3. Names that exist only in the second list.
# 4. Names that are common to both lists.

list_name = input("Enter names for the first list: ").split()
list_one = set(list_name)

list_nameTwe = input("Enter names for the second list: ").split()
list_Twe = set(list_nameTwe)


# All unique names from both lists
Total_name = list_one.union(list_Twe)

print("\n--- All Names ---")
print(Total_name)


# Names only in the first list
print("\n--- Names Only in First List ---")
for name in list_one:
    if name not in list_Twe:
        print(name)


# Names only in the second list
print("\n--- Names Only in Second List ---")
for nam in list_Twe:
    if nam not in list_one:
        print(nam)


# Common names in both lists
print("\n--- Common Names ---")
for n in list_one:
    if n in list_Twe:
        print(n)
