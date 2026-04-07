import random


def gen_numbers():
    valid_numbers = []

    for num in range(20000, 30001):
        # Only requirement: divisible by 2, 3, and 4 → divisible by 12
        if num % 12 == 0:
            valid_numbers.append(num)

    return random.sample(valid_numbers, 5)