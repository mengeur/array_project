n = int(input("Сколько чисел? (макс. 15): "))
if n > 15:
    print('чисел должно быть не больше 15!')
else:
    a = [int(input()) for i in range(n)]
    print("Массив:", *a)