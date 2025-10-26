import random

def calculate_hit(name, weapon):
    baas = len(name)
    bonus = random.randint(0, len(weapon))
    return baas + bonus