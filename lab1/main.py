import random


def display_matrix(matrix, title):
    print(f"\n{title}:")
    for row in matrix:
        print(" ".join(f"{val:4}" for val in row))


def main():
    print("Сорочан Ярослав Сергійович")
    print("Лабораторна робота №1, Варіант 11")

    n = 3
    matrix_a = [[random.randint(0, 99) for _ in range(n)] for _ in range(n)]

    display_matrix(matrix_a, "Матриця А (до обробки)")

    try:
        i_coord = int(input("\nВведіть номер рядка i (1-3): "))
        j_coord = int(input("Введіть номер стовпця j (1-3): "))

        if 1 <= i_coord <= n and 1 <= j_coord <= n:
            element = matrix_a[i_coord - 1][j_coord - 1]

            display_matrix(matrix_a, "Матриця А (після обробки)")

            print(f"\nЗначення a[{i_coord}][{j_coord}] матриці А: {element}")
        else:
            print(f"\nПомилка: індекси мають бути в межах від 1 до {n}.")

    except ValueError:
        print("\nПомилка: введіть коректні цілі числа.")


if __name__ == "__main__":
    main()