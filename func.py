# We're not using the function 'sum' here,
# We're referring to the function object that the
# variable 'sum' is pointing to
print(sum)  # <built-in function sum>
# sum()

## Default function return value is 'None'
result = print("Hola")
print(result)  # None says, this function doesnt have a return value

# In Python a function either perform some action or return a value,
# It doesnt do both. The 'print()' function performs an action and sum() returns a value

## type()
print(type("Python"))  # returns the type of a given object

# some functions that only work on certain types of objects: len()

## Methods
# Some functions live on a specific type of object called 'methods'
# eg: strings have replace(), join() etc

## Positional Arguments: Order of the arguments is significant
print(1, 2, 3, 4)  # We're passing 4 positional arguments

## Keyword arguments
print(1, 2, 3, 4, sep="--")
print(1, 2, 3, 4, sep=", ", end="!!\n")
# Order doesnt matter in the case of named arguments
print(1, 2, 3, 4, end="!!\n", sep=", ")

# Keyword arguments MUST come after positional arguments or you'll raise an exception
# print(end="!!\n", sep=",", 1,2,3)

print(sum([4, 2, 74, 4], start=0))


def greet(name):
    print("Hello", name)


greet(name="james")  # Caller of greet() function

# Typically, the function that does use print instead of returning are
# surface level function, Sole purpose of calling other function and print things to the screen

import math


def quadratic(a, b, c):
    x1 = -1 * b / (2 * a)
    x2 = math.sqrt(b**2 - 4 * a * c) / (2 * a)
    return (x1 + x2), (x1 - x2)


def main(arguments):
    a, b, c = (float(x) for x in arguments)
    solution1, solution2 = quadratic(a, b, c)
    print(f"x = {solution1} or {solution2}")


square = lambda n: n**2
print(square(2))

numbers = [2, 1, 3, 4, 7, 11, 18, 29]

for n in numbers:
    if n < 10:
        print(f"{n = }")
    else:
        print(f"{n} = {n - 10}")

result = sorted(numbers, key=lambda x: x if x < 10 else x - 10)
print(result)


## Multiple Arguments using Asterisks (*)
# Captures all positional argumemts into a Tuple
def greeting(*names):
    for name in names:
        print(f"Hello {name}")


greeting("joy", "james", "jeffin")
r = greeting()  # Its not an error to give zero argument, when using *
print(r)

import os


def breaker():
    print("*" * os.get_terminal_size().columns)


breaker()


## Keyword only argument
def notification(*names, greetings):
    for greeting, name in zip(greetings, names):
        print(f"{greeting} {name}")


notification("james", "Garry", "michael", greetings=["Hola", "hie", "hello"])


## A Function that doesnt capture any number of
# positional arguments, but does only have keyword-only argument
def test(*, x, y):
    print(x + y)


test(x=3, y=2)

breaker()


## Arbitrary keyword arguments
def message(name, **others):
    print(f"{name} has...", end=" ")
    for key, value in others.items():
        print(f"{value} {key}", end=", ")
    print("Thats all")


message("James", ducks=4, cups=2, pen=8)


def func(positional, *args, keyword_only, **kwargs):
    print(f"{positional = }, {args = }, {keyword_only = }, {kwargs = }")


func(1, 2, 3, keyword_only=5, y=5, z=10)

## Function Vs new class instance
# If an object can be called, its a callable and its okay to refer it as a function to
# Functions are callables because they run your code and Classes are also callables because they return a new instance
print(enumerate)  # class
print(sum)  # function

from datetime import datetime

dt = datetime(year=2026, month=1, day=12, hour=21, minute=10, second=36)
print(dt)

## Decorators: Callables which accept callables and return callables

# @property decorator
print(property)  # its a class, not a function

from contextlib import suppress

with suppress(ValueError):
    int("Hola chico")

## In python: Classes, Functions, instances of classes are all callables
# It checls whether the objects passed as argument
# has __call__ method
print(callable(len))

# we can also do:
print(hasattr(len, "__call__"))

from operator import getitem, itemgetter

get_a_and_b = itemgetter("a", "b")
data = {"a": 3, "b": 7, "c": 9}
print(
    get_a_and_b(data)
)  # itemgetter is a class, with __call__, which makes its class instances callable
print(
    getitem(
        data,
        "b",
    ),
    getitem(data, "a"),
)


def function(a, b, /, c, d, *, e, f):
    print(a, b, c, d, e, f)


function(1, 2, 3, 4, e=5, f=6)
