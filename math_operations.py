import math

def find_factorial(value):
    if value < 0:
        return None
    return math.factorial(int(value))


def find_compound_interest(amount, percentage, duration):
    total = amount * (1 + percentage / 100) ** duration
    interest_value = total - amount
    return interest_value


def calculate_trigonometry(degree):
    radians = math.radians(degree)
    return math.sin(radians), math.cos(radians), math.tan(radians)


def circle_area(radius):
    return math.pi * radius ** 2


def rectangle_area(length, breadth):
    return length * breadth


def triangle_area(base, height):
    return 0.5 * base * height


def calculate_log(number):
    if number <= 0:
        return None
    return math.log10(number)