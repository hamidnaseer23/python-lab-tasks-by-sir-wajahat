"""
===================================================
COMPLETE PYTHON LAB TASK #2 - ALL IN ONE FILE
===================================================

Submitted To: Mr. Wajahat Arshad
Submitted By: [YOUR NAME]
Roll No: [YOUR ROLL NUMBER]
Course: AI (Lab)
Task: 02

This file contains all 4 tasks:
1. List Operations
2. Tuple Operations
3. Dictionary Operations
4. Set Operations
"""

print("\n" + "="*70)
print("            PYTHON DATA STRUCTURES LAB TASK #2")
print("="*70)
print("Name: [YOUR NAME]")
print("Roll No: [YOUR ROLL NUMBER]")
print("="*70 + "\n")

# ====================================================
# TASK 1: LIST OPERATIONS
# ====================================================
print("\n" + "#"*70)
print("#" + " "*20 + "TASK 1: LIST OPERATIONS" + " "*22 + "#")
print("#"*70 + "\n")

# Creating a list with mixed data types
my_list = [1, 2, 3, "apple", "banana", 4.5, True, "orange", 10, 15.5]
print("1️⃣ ORIGINAL LIST:")
print("   ", my_list)
print("   📊 Data type:", type(my_list))
print("   📏 Length:", len(my_list))

# Accessing elements
print("\n2️⃣ ACCESSING ELEMENTS:")
print("   • First element (index 0):", my_list[0])
print("   • Third element (index 2):", my_list[2])
print("   • Last element (index -1):", my_list[-1])
print("   • Fifth element (index 4):", my_list[4])

# Slicing operations
print("\n3️⃣ SLICING OPERATIONS:")
print("   • Elements 1-4 [1:5]:", my_list[1:5])
print("   • First 3 elements [:3]:", my_list[:3])
print("   • Last 3 elements [-3:]:", my_list[-3:])
print("   • Every 2nd element [::2]:", my_list[::2])
print("   • Reverse list [::-1]:", my_list[::-1])

# List methods
print("\n4️⃣ LIST METHODS:")
my_list.append("new item")
print("   • After append('new item'):", my_list)

my_list.insert(2, "inserted")
print("   • After insert at index 2:", my_list)

my_list.remove("apple")
print("   • After remove('apple'):", my_list)

popped_item = my_list.pop()
print("   • Popped item:", popped_item)
print("   • After pop():", my_list)

popped_index = my_list.pop(3)
print("   • Popped index 3:", popped_index)
print("   • After pop(3):", my_list)

# List information and operations
print("\n5️⃣ LIST INFORMATION:")
print("   • Current length:", len(my_list))
print("   • Index of 'banana':", my_list.index("banana"))
print("   • Count of 1:", my_list.count(1))
my_list.sort(key=str)  # Sort as strings to handle mixed types
print("   • Sorted list (as strings):", my_list)

# Iterating through list
print("\n6️⃣ ITERATING THROUGH LIST:")
for i, item in enumerate(my_list):
    print(f"   • Index {i}: {item}")

# List comprehension
print("\n7️⃣ LIST COMPREHENSION:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [x**2 for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
print("   • Original numbers:", numbers)
print("   • Squares:", squares)
print("   • Even numbers:", evens)


# ====================================================
# TASK 2: TUPLE OPERATIONS
# ====================================================
print("\n\n" + "#"*70)
print("#" + " "*20 + "TASK 2: TUPLE OPERATIONS" + " "*22 + "#")
print("#"*70 + "\n")

# Creating a tuple
my_tuple = (10, 20, 30, "hello", "world", 40.5, 10, "Python", 50, 60)
print("1️⃣ ORIGINAL TUPLE:")
print("   ", my_tuple)
print("   📊 Data type:", type(my_tuple))
print("   📏 Length:", len(my_tuple))

# Accessing elements
print("\n2️⃣ ACCESSING ELEMENTS:")
print("   • First element (index 0):", my_tuple[0])
print("   • Fourth element (index 3):", my_tuple[3])
print("   • Last element (index -1):", my_tuple[-1])
print("   • Second last (index -2):", my_tuple[-2])

# Slicing tuples
print("\n3️⃣ SLICING OPERATIONS:")
print("   • Elements 1-5 [1:6]:", my_tuple[1:6])
print("   • Elements from index 2 [2:]:", my_tuple[2:])
print("   • First 4 elements [:4]:", my_tuple[:4])
print("   • Elements in reverse [::-1]:", my_tuple[::-1])
print("   • Every 2nd element [::2]:", my_tuple[::2])

# Tuple methods
print("\n4️⃣ TUPLE METHODS:")
print("   • Count of 10:", my_tuple.count(10))
print("   • Index of 'hello':", my_tuple.index("hello"))
print("   • Index of 'Python':", my_tuple.index("Python"))

# Tuple information
print("\n5️⃣ TUPLE INFORMATION:")
print("   • Length:", len(my_tuple))
print("   • Type:", type(my_tuple))
print("   • Min (numeric only):", min([x for x in my_tuple if isinstance(x, (int, float))]))
print("   • Max (numeric only):", max([x for x in my_tuple if isinstance(x, (int, float))]))

# Demonstrating immutability
print("\n6️⃣ IMMUTABILITY DEMONSTRATION:")
print("   • Tuples CANNOT be changed after creation")
print("   • This would cause an error: my_tuple[0] = 100")
print("   • Error: 'tuple' object does not support item assignment")

# Tuple unpacking
print("\n7️⃣ TUPLE UNPACKING:")
a, b, c, d, e, f, g, h, i, j = my_tuple
print(f"   • Unpacked values: {a}, {b}, {c}, {d}, {e}, {f}, {g}, {h}, {i}, {j}")

# Partial unpacking with *
print("   • Partial unpacking:")
first, second, *rest = my_tuple
print(f"   • First: {first}, Second: {second}, Rest: {rest}")

# Nested tuples
print("\n8️⃣ NESTED TUPLES:")
nested_tuple = (1, 2, (3, 4, 5), (6, 7, 8, 9), "nested")
print("   • Nested tuple:", nested_tuple)
print("   • Access nested element [2][1]:", nested_tuple[2][1])
print("   • Access nested element [3][2]:", nested_tuple[3][2])

# Tuple concatenation and repetition
print("\n9️⃣ TUPLE OPERATIONS:")
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
print("   • Concatenation:", tuple1 + tuple2)
print("   • Repetition (tuple1 * 3):", tuple1 * 3)
print("   • Check membership (2 in tuple1):", 2 in tuple1)
print("   • Check membership (10 in tuple1):", 10 in tuple1)


# ====================================================
# TASK 3: DICTIONARY OPERATIONS
# ====================================================
print("\n\n" + "#"*70)
print("#" + " "*20 + "TASK 3: DICTIONARY OPERATIONS" + " "*20 + "#")
print("#"*70 + "\n")

# Creating a dictionary
my_dict = {
    "name": "Maaz Ali",
    "age": 20,
    "city": "Sialkot",
    "student": True,
    "courses": ["AI", "Python", "Data Structures"],
    "grades": {"AI": "A", "Python": "B+", "Data Structures": "A-"},
    "cgpa": 3.75,
    "university": "Grand Asian University Sialkot",
    "semester": 3
}
print("1️⃣ ORIGINAL DICTIONARY:")
for key, value in my_dict.items():
    print(f"   • {key}: {value}")

# Accessing values
print("\n2️⃣ ACCESSING VALUES:")
print("   • Name (using key):", my_dict["name"])
print("   • Age (using get()):", my_dict.get("age"))
print("   • Courses:", my_dict["courses"])
print("   • City:", my_dict.get("city", "Not found"))
print("   • Non-existent key (get):", my_dict.get("phone", "Not found"))

# Adding new key-value pairs
print("\n3️⃣ ADDING NEW ITEMS:")
my_dict["email"] = "maaz@example.com"
my_dict["phone"] = "+92 300 1234567"
my_dict["address"] = "Sialkot, Pakistan"
print("   • After adding email, phone, and address:")
for key, value in my_dict.items():
    print(f"   • {key}: {value}")

# Updating values
print("\n4️⃣ UPDATING VALUES:")
my_dict["age"] = 21
my_dict["city"] = "Lahore"
my_dict["cgpa"] = 3.82
print("   • After updating age, city, and cgpa:")
print(f"   • New age: {my_dict['age']}")
print(f"   • New city: {my_dict['city']}")
print(f"   • New CGPA: {my_dict['cgpa']}")

# Dictionary methods
print("\n5️⃣ DICTIONARY METHODS:")
print("   • Keys:", list(my_dict.keys()))
print("   • Values:", list(my_dict.values()))
print("   • Items:", list(my_dict.items()))
print("   • Length:", len(my_dict))

# Removing items
print("\n6️⃣ REMOVING ITEMS:")
removed_phone = my_dict.pop("phone")
print(f"   • Removed 'phone': {removed_phone}")

removed_address = my_dict.pop("address", "Not found")
print(f"   • Removed 'address': {removed_address}")

last_item = my_dict.popitem()
print(f"   • Last item removed (popitem): {last_item}")

print("   • Dictionary after removals:", list(my_dict.keys()))

# Nested dictionary access
print("\n7️⃣ ACCESSING NESTED DICTIONARY:")
print("   • AI Grade:", my_dict["grades"]["AI"])
print("   • Python Grade:", my_dict["grades"]["Python"])
print("   • Data Structures Grade:", my_dict["grades"]["Data Structures"])
print("   • Second course:", my_dict["courses"][1])

# Updating dictionary
print("\n8️⃣ UPDATING DICTIONARY:")
my_dict.update({"year": 2026, "department": "CS & SE"})
print("   • After update:", list(my_dict.keys()))

# Dictionary comprehension
print("\n9️⃣ DICTIONARY COMPREHENSION:")
squares_dict = {x: x**2 for x in range(1, 6)}
cubes_dict = {x: x**3 for x in range(1, 6)}
print("   • Squares:", squares_dict)
print("   • Cubes:", cubes_dict)

# Iterating through dictionary
print("\n🔟 ITERATING THROUGH DICTIONARY:")
print("   • Key-Value pairs:")
for key, value in my_dict.items():
    if isinstance(value, dict):
        print(f"   • {key}:")
        for sub_key, sub_value in value.items():
            print(f"       {sub_key}: {sub_value}")
    elif isinstance(value, list):
        print(f"   • {key}: {', '.join(map(str, value))}")
    else:
        print(f"   • {key}: {value}")


# ====================================================
# TASK 4: SET OPERATIONS
# ====================================================
print("\n\n" + "#"*70)
print("#" + " "*20 + "TASK 4: SET OPERATIONS" + " "*23 + "#")
print("#"*70 + "\n")

# Creating sets
set1 = {1, 2, 3, 4, 5, 5, 5, 5, 6, 7}  # Duplicates will be removed
set2 = {4, 5, 6, 7, 8, 9, 10}
set3 = {1, 2, 3, 4, 5}
set4 = {4, 5, 6, 7, 8}
set5 = {1, 2, 3}

print("1️⃣ ORIGINAL SETS:")
print("   • Set1:", set1, "(notice duplicates are removed automatically)")
print("   • Set2:", set2)
print("   • Set3:", set3)
print("   • Set4:", set4)
print("   • Set5:", set5)

# Basic set properties
print("\n2️⃣ SET PROPERTIES:")
print("   • Type of set1:", type(set1))
print("   • Length of set1:", len(set1))
print("   • Length of set2:", len(set2))
print("   • Is 3 in set1?", 3 in set1)
print("   • Is 10 in set1?", 10 in set1)

# Union operations
print("\n3️⃣ UNION OPERATIONS (combine all elements):")
print("   • Set1 ∪ Set2 (| operator):", set1 | set2)
print("   • Set1 ∪ Set2 (union method):", set1.union(set2))
print("   • Set1 ∪ Set3 ∪ Set4:", set1.union(set3, set4))

# Intersection operations
print("\n4️⃣ INTERSECTION OPERATIONS (common elements):")
print("   • Set1 ∩ Set2 (& operator):", set1 & set2)
print("   • Set1 ∩ Set2 (intersection method):", set1.intersection(set2))
print("   • Set3 ∩ Set4:", set3 & set4)
print("   • Common in all sets:", set1.intersection(set2, set3, set4))

# Difference operations
print("\n5️⃣ DIFFERENCE OPERATIONS (elements in first but not second):")
print("   • Set1 - Set2 (- operator):", set1 - set2)
print("   • Set1.difference(set2):", set1.difference(set2))
print("   • Set2 - Set1:", set2 - set1)
print("   • Set3 - Set4:", set3 - set4)

# Symmetric difference
print("\n6️⃣ SYMMETRIC DIFFERENCE (elements in either but not both):")
print("   • Set1 ^ Set2 (^ operator):", set1 ^ set2)
print("   • Set1.symmetric_difference(set2):", set1.symmetric_difference(set2))
print("   • Set3 ^ Set4:", set3 ^ set4)

# Subset and superset
print("\n7️⃣ SUBSET AND SUPERSET RELATIONSHIPS:")
print("   • Is Set5 subset of Set1?", set5.issubset(set1))
print("   • Is Set1 superset of Set5?", set1.issuperset(set5))
print("   • Is Set3 subset of Set2?", set3.issubset(set2))
print("   • Is Set2 superset of Set3?", set2.issuperset(set3))
print("   • Are Set3 and Set4 disjoint?", set3.isdisjoint(set4))
print("   • Are Set1 and Set5 disjoint?", set1.isdisjoint(set5))

# Adding and removing elements
print("\n8️⃣ MODIFYING SETS:")
set1.add(8)
print("   • After adding 8 to set1:", set1)

set1.add(9)
print("   • After adding 9 to set1:", set1)

set1.remove(1)
print("   • After removing 1 from set1:", set1)

set1.discard(10)  # Won't raise error if element doesn't exist
print("   • After discarding 10 (no error if not exists):", set1)

popped = set1.pop()  # Removes and returns an arbitrary element
print(f"   • Popped arbitrary element: {popped}")
print("   • After pop():", set1)

set1.clear()
print("   • After clear():", set1)
set1 = {1, 2, 3, 4, 5, 6, 7}  # Restore for further operations

# Set operations with multiple sets
print("\n9️⃣ MULTIPLE SET OPERATIONS:")
print("   • Union of all sets:", set1.union(set2, set3, set4))
print("   • Intersection of all:", set1.intersection(set2, set3))
print("   • Difference of set1 from all others:", set1.difference(set2, set3))

# Set comprehension
print("\n🔟 SET COMPREHENSION:")
squares_set = {x**2 for x in range(1, 11)}
even_set = {x for x in range(1, 21) if x % 2 == 0}
odd_set = {x for x in range(1, 21) if x % 2 == 1}
print("   • Squares of 1-10:", squares_set)
print("   • Even numbers 1-20:", even_set)
print("   • Odd numbers 1-20:", odd_set)

# Frozen set (immutable set)
print("\n1️⃣1️⃣ FROZEN SET (Immutable):")
frozen = frozenset([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("   • Frozen set:", frozen)
print("   • Type:", type(frozen))
print("   • Length:", len(frozen))
print("   • Operations work on frozen set:")
print("   • Union with regular set:", frozen | {11, 12, 13})
print("   • Intersection with regular set:", frozen & {5, 6, 7, 15})
print("   • But cannot modify frozen set:")
print("   • frozen.add(11) would raise AttributeError")

# Practical applications
print("\n1️⃣2️⃣ PRACTICAL APPLICATIONS:")
# Remove duplicates from list
list_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5]
unique_list = list(set(list_with_duplicates))
print("   • Original list with duplicates:", list_with_duplicates)
print("   • After removing duplicates:", unique_list)

# Find common elements
students_math = {"Ali", "Sara", "Ahmed", "Fatima"}
students_physics = {"Ahmed", "Fatima", "Bilal", "Ayesha"}
students_chemistry = {"Fatima", "Bilal", "Sara", "Usman"}
print("   • Students in Math:", students_math)
print("   • Students in Physics:", students_physics)
print("   • Students in Chemistry:", students_chemistry)
print("   • In all three subjects:", students_math & students_physics & students_chemistry)
print("   • In Math but not Physics:", students_math - students_physics)
print("   • In any subject (union):", students_math | students_physics | students_chemistry)
