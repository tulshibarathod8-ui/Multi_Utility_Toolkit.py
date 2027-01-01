import os

def make_file(filename):
    try:
        with open(filename, "a"):
            pass
        return "File created successfully!"
    except OSError:
        return "Error: Cannot create file!"


def save_file(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    return "Data saved successfully!"


def get_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "Error: File does not exist!"


def add_file(filename, content):
    with open(filename, "a") as file:
        file.write(content + "\n")
    return "Data added successfully!"