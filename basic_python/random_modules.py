# Python Random Module
# In Python, the built-in random module is used to randomly generate numbers as well as
# randomly manipulate collections such as lists and strings.

# This module can be used when imported at the top of a Python file:
import random

# The random variable can then be used for executing the module's built-in methods,
# like the .random() method below:
print("Basic random float (0 to 1):", random.random())


# ==========================================
# Random Module Methods & Suitable Examples
# ==========================================

# 1. .choice()
# Returns a random item chosen from a non-empty sequence (such as a list, tuple, or string).
fruits = ["apple", "banana", "cherry", "mango"]
print("1. choice():", random.choice(fruits))


# 2. .choices()
# Returns a list of randomly selected elements from a given sequence, allowing for
# weighted probabilities and repetition (sampling with replacement).
loot_items = ["Common Coin", "Rare Gem", "Epic Sword"]
weights = [70, 25, 5]  # 70% chance for Coin, 25% for Gem, 5% for Sword
print("2. choices():", random.choices(loot_items, weights=weights, k=4))


# 3. .getrandbits()
# Generates a non-negative Python integer with a specified number of random bits.
# Example: 8 bits generates an integer from 0 to 255 (2^8 - 1)
print("3. getrandbits(8):", random.getrandbits(8))


# 4. .randint()
# Generates a random integer within a specified range including both endpoints [a, b].
dice_roll = random.randint(1, 6)
print("4. randint(1, 6):", dice_roll)


# 5. .random()
# Returns a pseudo-random floating-point number between 0.0 (inclusive) and 1.0 (exclusive).
probability = random.random()
print("5. random():", round(probability, 4))


# 6. .randrange()
# Selects a random number from a defined range of int values: randrange(start, stop, step).
# Note: 'stop' is exclusive, just like Python's built-in range().
even_number = random.randrange(0, 20, 2)  # Random even number from 0 to 18
print("6. randrange(0, 20, 2):", even_number)


# 7. .sample()
# Returns a list of unique items randomly selected from a given population (without replacement).
lottery_pool = list(range(1, 50))
winning_numbers = random.sample(lottery_pool, k=5)
print("7. sample():", winning_numbers)


# 8. .seed()
# Initializes a pseudo-random number generator with a seeded value so results are reproducible.
random.seed(42)
first_run = [random.randint(1, 100) for _ in range(3)]
random.seed(42)  # Resetting the same seed produces the exact same sequence
second_run = [random.randint(1, 100) for _ in range(3)]
print("8. seed(42) reproducible:", first_run, "==", second_run)

# Reset seed back to system time for true randomness going forward
random.seed()


# 9. .shuffle()
# Takes a list and randomly re-orders the items in place (modifies the original list).
deck = ["Ace", "King", "Queen", "Jack"]
random.shuffle(deck)
print("9. shuffle():", deck)


# 10. .triangular()
# Returns a random floating-point number within a range [low, high], biased toward a 'mode'.
# Example: Delivery time between 20 and 60 mins, most likely around 30 mins
delivery_mins = random.triangular(20, 60, 30)
print("10. triangular(20, 60, 30):", round(delivery_mins, 2))


# 11. .uniform()
# Returns a pseudo-random floating-point number between two given numbers [a, b].
temperature = random.uniform(18.5, 32.0)
print("11. uniform(18.5, 32.0):", round(temperature, 2))
