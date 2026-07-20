# Python dont have function overloading, but its possible to attain something similar


# def greet(name):
#     print("Hello", name)


# def greet():
#     print("Hello World")


# greet()
# greet("Sam")


def greet(name="world"):
    print("hello", name)


greet()
greet("james")


## Using Factory functions, to create and return instances
import json


class User:
    def __init__(self, id, name, email):
        self.id, self.name, self.email = id, name, email

    @classmethod
    def from_json(cls, json_string):
        data = json.loads(json_string)
        return cls(data["id"], data["name"], data["email"])

    def __repr__(self) -> str:
        return f"User({self.id!r}, {self.name!r}, {self.email!r})"


user = User(4, "james", "j@gmail.com")
print(user)
# if we have a json data we could use -
# from_json() class method to return that json data to user object

user_json = '{"id": 3564573245, "name": "Jose", "email": "[email protected]"}'
user = User.from_json(user_json)
print(user)

# class methods are a common way to make factory functions,
# but there are not the only way


class AnotherUser:
    def __init__(self, id, name, email):
        self.id, self.name, self.email = id, name, email

    def __repr__(self):
        return f"User({self.id!r}, {self.name!r}, {self.email!r})"


def user_from_json(json_string):
    data = json.loads(json_string)
    return AnotherUser(data["id"], data["name"], data["email"])


# UNpacking iterables
things = ["duck", "keyboard", "mug", "computer"]
print(*things)

five_to_ten = (5, 10)
print(range(*five_to_ten))

tens_up_to_fifty = [
    0,
    50,
    10,
]
print(range(*tens_up_to_fifty))


def function(name, age, subject):
    print(f"{name} is {age} years old and good at {subject}")


function(*["jose", 12, "maths"])

# 3 Default arguments
import random


def message(color=random.choice(["red", "pink", "yellow"])):
    print(color)


# default argument values are only evaluated once
message()
message()
message()

# Default values are evaluated when function is defined, not when its called
print(message.__defaults__)  # See default arguments attached to a function


## Mutable default arguments
class Task:
    def __init__(self, tasks=[]) -> None:
        self.tasks = tasks

    def add_task(self, task):
        self.tasks.append(task)


mon = Task()
mon.add_task("draw")
tue = Task()
print(mon.tasks)
print(tue.tasks)

init_tasks = ["run", "eat"]
wed = Task(init_tasks)
thur = Task(init_tasks)
wed.add_task("write")
print(wed.tasks)
print(thur.tasks)


def new_func(name="world"):
    """Greetings function"""
    print("Hello", name)


# import os
print("#" * 42)
new_func()
print(new_func.__defaults__)
print(new_func.__name__)
print(new_func.__doc__)
new_func.__secretdata__ = "alien files"
print(new_func.__secretdata__)

import time


## Managing state with function attributes
def timestamp_logger():
    timestamp_logger.log.append(time.time())


timestamp_logger.log = []

timestamp_logger()
timestamp_logger()

print(*timestamp_logger.log)
