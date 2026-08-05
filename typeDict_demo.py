from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int
    email: str

new_person: Person = {
    "name": "Rohan Pathak",
    "age": 20,
    "email": "rohan.pathak@example.com"
}

print(new_person)
