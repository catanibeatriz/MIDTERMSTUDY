# INDICATE THE TYPE OF EACH EXPRESSION

# 1. 2+3 → int (int + int = int)
print(type(2+3))           # <class 'int'>
print("2+3 →", "int")

# 2. 6/2 → float (/ ALWAYS returns float)
print(type(6/2))           # <class 'float'>
print("6/2 →", "float")

# 3. 2 != 3 → bool (comparison operators return bool)
print(type(2 != 3))        # <class 'bool'>
print("2 != 3 →", "bool")

# 4. 5 or 6 → int (or returns first TRUTHY value, which is 5, an int)
print(type(5 or 6))        # <class 'int'>
print("5 or 6 →", "int")

# 5. print → Function_Or_Method (no parentheses = the object itself)
print(type(print))         # <class 'builtin_function_or_method'>
print("print →", "Function_Or_Method")

# 6. print(2*2) → NoneType (print() always returns None)
print(type(print(2*2)))    # <class 'NoneType'>
print("print(2*2) →", "NoneType")

# 7. "abc".find → Function_Or_Method (no parentheses = the method object)
print(type("abc".find))    # <class 'builtin_function_or_method'>
print('"abc".find →', "Function_Or_Method")

# 8. "bubu"*2 → String (str * int = str)
print(type("bubu"*2))      # <class 'str'>
print('"bubu"*2 →', "String")

# 9. "bubu"*(4/2) → ERROR! (4/2 is float 2.0, can't multiply str by float)
# This raises TypeError — cannot multiply sequence by non-int of type 'float'
print('"bubu"*(4/2) →', "ERROR (TypeError: can't multiply sequence by non-int of type 'float')")

# 10. ["abc", 2] → List
print(type(["abc", 2]))    # <class 'list'>
print('["abc", 2] →', "List")

# 11. "abc"[2] → String (indexing a string returns a single character = string)
print(type("abc"[2]))      # <class 'str'>
print('"abc"[2] →', "String")

# 12. "abcabcabc".split("a") → List (split() always returns a list)
print(type("abcabcabc".split("a")))  # <class 'list'>
print('"abcabcabc".split("a") →', "List")

# INDICATE THE RESULT OF EACH OPERATION

# 1. 2+3 → 5
print("2+3 →", 2+3)

# 2. 6/2 → 3.0 (/ ALWAYS returns float)
print("6/2 →", 6/2)

# 3. 2 != 3 → True
print("2 != 3 →", 2 != 3)

# 4. 5 or 6 → 5 (or returns FIRST truthy value)
print("5 or 6 →", 5 or 6)

# 5. [1,2,3].append("John") → None (append modifies in place, returns None)
print("[1,2,3].append('John') →", [1,2,3].append("John"))

# 6. "bubu"*2 → bubububu
print('"bubu"*2 →', "bubu"*2)

# 7. "bubu"*(4/2) → ERROR! 4/2 = 2.0 (float), can't multiply str by float
# TypeError: can't multiply sequence by non-int of type 'float'
print('"bubu"*(4/2) → ERROR: TypeError — cannot multiply str by float (2.0)')

# 8. len(["abc", 2]) → 2 (list has 2 elements)
print('len(["abc", 2]) →', len(["abc", 2]))

# 9. 2 + 3 * 2 ** 2
# Precedence: ** first → 2**2=4, then * → 3*4=12, then + → 2+12=14
print("2 + 3 * 2 ** 2 →", 2 + 3 * 2 ** 2)