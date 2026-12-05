
import math
import random

print(f'Random number: {random.random()}')
print(f'Random number v2: {random.random() * 25}')
print(f'Random number between 0 and 1: {random.uniform(0, 1)}')
print(f'Random number between 1 and 10: {random.randint(1, 10)}')

colors: list[str] = ['red', 'green', 'blue', 'yellow', 'orange', 'purple']

print(f'Random color: {random.choice(colors)}')

color_random: int = math.floor( random.random() * len(colors) )

print(f'Random color v2 [Index:{color_random}]: {colors[color_random]}')