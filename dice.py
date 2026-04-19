import random

def roll_die(sides):
    return random.randint(1, sides)

def roll_dice(dice_number, die_sides, modifier):
    rolls = [roll_die(die_sides) for _ in range(dice_number)]
    total = sum(rolls) + modifier
    return rolls, total

def get_min_max_avg(dice_number, die_sides, modifier):
    min_result = dice_number * 1 + modifier
    max_result = dice_number * die_sides + modifier
    avg_result = (min_result + max_result) / 2
    return min_result, max_result, avg_result