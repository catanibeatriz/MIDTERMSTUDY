# TRACE EXECUTION IN ORDER — what does each print display?

a = 2
b = 3
c = "abc"

print(a, b, c)              # 2 3 abc
print(a, b, c, sep=",")     # 2,3,abc

a += 2                      # a is now 4
a == 5                      # False — but this is just an expression, NOT assignment!

print(a)                    # 4

print(c*(a-b))              # "abc" * (4-3) = "abc" * 1 = abc

d = c.find("b")             # "abc".find("b") = 1 (index of "b")
print(d)                    # 1

print(d and b)              # d=1 (truthy), so returns b → 3
print(d == True)            # 1 == True → True (in Python, True == 1)

e = str(a) + str(b) + str(c) + str(d)
# e = "4" + "3" + "abc" + "1" = "43abc1"
print(e)                    # 43abc1
print(e[1::2])              # index 1,3,5 → "3b1"  (3, b, 1)
print(e+e[::-1])            # e + reverse(e) = "43abc1" + "1cba34" = 43abc11cba34


