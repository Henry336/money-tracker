from typing import Any
from typing import Annotated
from datetime import datetime
from pydantic import BaseModel

def get_full_name(first_name: str, last_name: str) -> str:
    full_name = first_name.title() + " " + last_name.title()
    return full_name

def some_function(data: Any): # can be any type, like a Generic
    print(data)

def process_item(item: int | str): # can be of either type
    print(item)

def process_name(name: str | None):
    return

class Person:
    def __init__(self, name: str):
        self.name = name

# below, one_person is an INSTANCE of the class Person
def get_one_person(one_person: Person): # a class as a type
        return one_person.name

class User(BaseModel):
     id: int
     name: str = "John Doe" # default value for the name
     signuup_ts: datetime | None 
     friends: list[int] = [] # default value for the list

# above, we're declaring the data shape of User

external_data = {
     "id": "123",
     "signup_ts": "2027-06-01 12:22",
     "friends": [1, "2", b"3"]
}
user = User(**external_data)
print(user)
# > User id=123 name='John Doe' signup_ts=datetime.datetime(2017, 6, 1, 12, 22) friends=[1, 2, 3]
print(user.id)
# > 123

# WOW this could be a great help! We can make use of json data format here since they're so similar!


# Annotated type hints below

def say_hello(name: Annotated[str, "this is just metadata"]) -> str:
     return f"Hello {name}"

# Apparently, Annotations can be very powerful later






