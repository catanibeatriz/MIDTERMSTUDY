s = "hello world my name is John"

s.upper()           # → "HELLO WORLD MY NAME IS JOHN"
s.lower()           # → "hello world my name is john"
s.capitalize()      # → "Hello world my name is john" (only first letter)
print(s)
print(s.upper())
print(s.lower())
print(s.capitalize())
s.count(" ")        # → 5  (counts occurrences)
s.replace(" ", "!") # → "hello!world!my!name!is!John"
print(s.count(" "))
print(s.replace(" ", "!") )

s.split()           # → ["hello", "world", "my", "name", "is", "John"]
s.split("o")        # → splits wherever "o" appears
print(s.split())
print(s.split("o"))
s.find("world")     # → 6   (index where "world" starts)
s.find("xyz")       # → -1  (returns -1 if not found!)
print(s.find("world"))
print(s.find("xyz") )
s.strip()
print(s.strip())
name = "John"
age = 25
f"Hello, {name}. You are {age}."
# → "Hello, John. You are 25."
print(f"Hello, {name}. You are {age}.")

# removes whitespace from both ends