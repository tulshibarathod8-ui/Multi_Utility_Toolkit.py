import random
import string


def generate_number(minimum, maximum):
    return random.randint(minimum, maximum)


def generate_list(total, minimum, maximum):
    values = []

    for i in range(total):
        number = random.randint(minimum, maximum)
        values.append(number)

    return values


def generate_password(size):
    characters = string.ascii_letters + string.digits + "!@#$%&*"
    result = ""

    for i in range(size):
        result += random.choice(characters)

    return result


def generate_otp():
    code = ""

    for i in range(6):
        code += str(random.randint(0, 9))

    return code


def select_random(data, total):
    return random.sample(data, total)


def play_dice():
    player = random.randint(1, 6)
    computer = random.randint(1, 6)

    if player > computer:
        result = "You win!"
    elif player < computer:
        result = "Computer wins!"
    else:
        result = "It's a tie!"

    return player, computer, result