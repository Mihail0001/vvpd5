import numpy as np

array = None
rows, cols = 0, 0

def print_functions_menu():
    print("1. Напечатать индексы отрицательных элементов массива")
    print("2. Вывести на экран элементы массива, кратные 5, и их индексы")
    print("3. Найти количество положительных элементов массива, расположенных выше главной диагонали")
    print("4. Поменять местами первый и последний столбец")
    print("5. Вычислить сумму положительных элементов в строках без нулевых элементов")
    print("6. Назад")

def function_1():
    if array is None:
        print("Массив не создан!")
        return
    
    print("Индексы отрицательных элементов:")
    found = False
    for i in range(rows):
        for j in range(cols):
            if array[i][j] < 0:
                print(f"[{i}][{j}] = {array[i][j]}")
                found = True
    if not found:
        print("Отрицательных элементов нет")

def function_2():
    if array is None:
        print("Массив не создан!")
        return
    
    print("Элементы, кратные 5, и их индексы:")
    found = False
    for i in range(rows):
        for j in range(cols):
            if array[i][j] % 5 == 0:
                print(f"[{i}][{j}] = {array[i][j]}")
                found = True
    if not found:
        print("Элементов, кратных 5, нет")

def function_3():
    if array is None:
        print("Массив не создан!")
        return
    
    if rows != cols:
        print("Массив не квадратный! Главная диагональ определена только для квадратных матриц")
        return
    
    count = 0
    for i in range(rows):
        for j in range(cols):
            if j > i and array[i][j] > 0:
                count += 1
    print(f"Количество положительных элементов выше главной диагонали: {count}")

def function_4():
    if array is None:
        print("Массив не создан!")
        return
    
    if cols < 2:
        print("Нужно минимум 2 столбца для замены!")
        return
    
    print("Массив до замены:")
    print(array)
    
    temp = array[:, 0].copy()
    array[:, 0] = array[:, -1]
    array[:, -1] = temp
    
    print("\nМассив после замены первого и последнего столбцов:")
    print(array)

def function_5():
    if array is None:
        print("Массив не создан!")
        return
    
    total_sum = 0
    rows_without_zeros = []
    
    for i in range(rows):
        has_zero = False
        for j in range(cols):
            if array[i][j] == 0:
                has_zero = True
                break
        
        if not has_zero:
            rows_without_zeros.append(i)
            for j in range(cols):
                if array[i][j] > 0:
                    total_sum += array[i][j]
    
    if rows_without_zeros:
        print(f"Строки без нулевых элементов: {rows_without_zeros}")
        print(f"Сумма положительных элементов в этих строках: {total_sum}")
    else:
        print("В массиве нет строк без нулевых элементов")

while True:
    print("\n1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Функции")
    print("5. Выход")

    choice = input("Выберите: ")

    if choice == '1':
        rows = int(input("Строки: "))
        cols = int(input("Столбцы: "))
        print(f"Размер: {rows}x{cols}")

    elif choice == '2':
        if rows == 0 or cols == 0:
            print("Сначала введите размер!")
            continue

        print("1. Ручной ввод")
        print("2. Автоматический ввод")
        mode = input("Выберите: ")

        if mode == '1':
            array = np.zeros((rows, cols), dtype=int)
            for i in range(rows):
                for j in range(cols):
                    array[i][j] = int(input(f"[{i}][{j}]: "))
        elif mode == '2':
            array = np.random.randint(-50, 51, size=(rows, cols))
        print("Массив создан!")

    elif choice == '3':
        if array is None:
            print("Массив не создан!")
        else:
            print(f"Массив {rows}x{cols}:")
            print(array)
    
    elif choice == '4':
        if array is None:
            print("Сначала создайте массив!")
        else:
            while True:
                print_functions_menu()
                func_choice = input("Выберите функцию: ")
                
                if func_choice == '1':
                    function_1()
                elif func_choice == '2':
                    function_2()
                elif func_choice == '3':
                    function_3()
                elif func_choice == '4':
                    function_4()
                elif func_choice == '5':
                    function_5()
                elif func_choice == '6':
                    break
                else:
                    print("Неверный выбор!")

    elif choice == '5':
        break
