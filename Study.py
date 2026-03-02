x = print("hello")   # prints "hello" to screen
type(x)              # → NoneType
print()
print(5+2-9)
print(2+3*5)
print( - - 5)

print("Not", "None")
print(4/2)
print(3.0*1.0)
print(2 ** (3+ 1.0))
print(2<3<1)
print(3>(0**0*4))
print(2>1 and 5)
prompt = 'What is the speed of the car?'
speed = input(prompt)
# screen shows: What is the speed of the car?
# user types: 17
# speed is now the STRING "17"

int(speed)        # → 17  (converted to int, but not saved anywhere)
int(speed) + 5    # → 22  (converts then adds)
print(speed)