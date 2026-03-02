divisor = 3
for num in range(0, 12, 3):
    print(num / divisor)
num = 0
count = 0
while num <= 19:
    if num % 3 == 0:
        count += 1
    num += 1
print("Numbers divisible by 3:", count)

Ress = "ha" * 3
print(Ress)
hi = "Hello"
who = "World"
print(hi + " " + who)
print(hi + who[:3] + who[4:])
print((hi + who).upper())
print("racecar"[::-1])
s = "hello world my name is John"
s.replace(" ", "!!").split("!!")
print(s.replace(" ", "!!").split("!!"))