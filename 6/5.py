a = int(input())
b = int(input())
# вложенное ветвление
if a > b:
    print('Первое число больше')
else:
    if a == b:
        print('Числа равны')
    else:
        print('Второе число больше')