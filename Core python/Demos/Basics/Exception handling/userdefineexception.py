class Ageerr(Exception):
    def __init__(self, age):
        self.age = age

    def __str__(self):
        return f'You are {self.age} year old babyy 😹'