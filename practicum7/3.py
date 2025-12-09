a = int(input("введите число"))
if (a ** 0.5) % 1 == 0:
    print('это полный квадрат')
else:
    while True:
        a = int(input("введите число"))
        if (a ** 0.5) % 1 == 0:
            print('это полный квадрат')
            break