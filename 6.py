try:
    num = int(input("Give me a number: "))
    print(num * 2)
except:
    print("That wasn't a valid number!")
try:
    # code that might crash
    num = int(input("Give me a number: "))
    result = 10 / num

except ValueError:
    print("That's not a number!")      # catches wrong type input

except ZeroDivisionError:
    print("Can't divide by zero!")     # catches division by zero

except:
    print("Something else went wrong") # catches anything else

else:
    print("Success! Result:", result)  # runs ONLY if no exception occurred


