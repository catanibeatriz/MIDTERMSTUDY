def get_multiple_of_six():
    while True:
        try:
            num = int(input("Enter a multiple of 6: "))
            if num % 6 == 0:
                return num
            else:
                print("That's not a multiple of 6, try again!")
        except ValueError:
            print("That's not a number, try again!")

# This line CALLS the function — add this!
result = get_multiple_of_six()
print("You entered:", result)