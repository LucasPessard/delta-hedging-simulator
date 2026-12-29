import random

def prix(n):
    action = 100
    for i in range(n):
        action = action + random.choice([-1, 1])
    return action

print(prix(252))
