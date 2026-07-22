numbers = [1, 2, 3, 4]
numbers.__add__([1, 2, 3])
# breakpoint()
print(numbers)
# print(numbers.co)
a = "5"
b = 5
print("a =", repr(a))
print("b =", b)

# Self documenting expression
print(f"{a = }")
print(f"{b = }")

# using -i flag
import sys

numbers = sys.argv[1:]
print(numbers)
print(sum(int(n) for n in numbers))

x = 5
y = 7

# assert x == y, f"{x = }, {y = }"
# Assert statement can be disabled in python
# command: python3 -O --> __debug__ --> False

import sys

print(sys.version)
