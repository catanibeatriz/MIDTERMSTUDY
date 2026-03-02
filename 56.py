# break — exit the loop immediately
while True:
    x = input("Type quit to exit: ")
    if x == "quit":
        break           # jumps out of the loop entirely
    print("You typed:", x)

# continue — skip rest of this iteration, go back to top
for n in range(10):
    if n % 2 == 0:
        continue        # skip even numbers
    print(n)            # only prints odd numbers
for i in range(5):
    print(i)
for letter in "hello":
    print(letter)