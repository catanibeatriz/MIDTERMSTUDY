# FUNCTION 1: Read a text file, print 3-letter words starting with "b"

def print_b_words(filename):
    file = open(filename, "r")
    for line in file:
        words = line.split()
        for word in words:
            if len(word) == 3 and word[0] == "b":
                print(word)
    file.close()

print_b_words("text.txt")

def get_divisors(n):
    divisors = []
    for i in range(1, n + 1):
        if n % i == 0:
            divisors.append(i)
    return divisors

print(get_divisors(47))
print(get_divisors(28))
def get_multiple_of_6():
    while True:
        try:
            num = int(input("Enter a multiple of 6: "))
            if num % 6 == 0:
                return num
            else:
                print("That is not a multiple of 6. Try again.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

result = get_multiple_of_6()
print(result)