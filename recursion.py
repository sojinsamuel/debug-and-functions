# function can call other function, and functions can also call themselves
# its often a bad idea, and not always
# it could also lead to a code to run forever, fortunately, there's a
# recursion limit in python
import sys

print(sys.getrecursionlimit())
# sys.setrecursionlimit(5)


def f(n):
    print(n)
    f(n + 1)


# f(1) # Leads to Recursion Error

# To avoid recursion RecursionError exception,
# our recursive functions should always have a base case,
# which stops our function from calling itself again


def factorial(n):
    if n < 0:
        raise ValueError("Negative numbers not accepted")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Functions can call others and themselves, is because of 'Call stack'
# For each new call ,it create a stack frame.
# Whenever a function is called, it gets added to the call stack until that function returns
# Each stack frame independently keeps track of its own variables

#####___For Example___######

# Stack Frame  Local Variables
# [1] factorial	 n=3
# [0] factorial	 n=4

##########

print(factorial(4))

# once we finaly reach a base case in a recursive function,
# it will return a value to the stack frame that called it

#############
# Stack Frame	Local Variables	Return
# [4] factorial	     n=0	     1
# [3] factorial	     n=1
# [2] factorial	     n=2
# [1] factorial	     n=3
# [0] factorial	     n=4
#############

# Recursion example used for traversing dictionaries of dictionaries


def print_tree(tree, prefix=""):
    for key, value in tree.items():
        line = f"{prefix}+-- {key}"
        if isinstance(value, dict):
            print(line)
            print_tree(
                value,
                prefix=prefix + "|   ",
            )
        else:
            print(f"{line}: {value}")


tree = {
    "a": None,
    "b": {"b1": None, "b2": None},
    "c": {
        "c1": None,
        "c2": {
            "c21": None,
            "c22": None,
        },
    },
}

print_tree(tree)
