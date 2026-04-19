import dice

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Потрібне число > 0")
        except ValueError:
            print("Введіть ціле число")

def get_modifier():
    while True:
        try:
            return int(input("Введіть поправку (наприклад, -5, +3, 0): "))
        except ValueError:
            print("Введіть ціле число")

def main():
    print("=== Помічник для кидків гральних кісток ===\n")
    
    dice_number = get_positive_int("Кількість кісток: ")
    die_sides = get_positive_int("Кількість граней (4,6,8,10,12,20): ")
    modifier = get_modifier()
    
    min_res, max_res, avg_res = dice.get_min_max_avg(dice_number, die_sides, modifier)
    
    rolls, total = dice.roll_dice(dice_number, die_sides, modifier)
    
    print("\n=== Результат ===")
    print(f"Кидок кісток {dice_number}к{die_sides}{modifier:+d}:")
    print(f"Значення кісток: {rolls}")
    print(f"Результат: {total}")
    print(f"Можливий діапазон [мін., сер., макс.]: [{min_res}, {avg_res:.1f}, {max_res}]")

if __name__ == "__main__":
    main()