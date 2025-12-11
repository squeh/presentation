number = input("Введите число: ")
numb = 11
numb_str = number

while numb >= 10:
    numb = 0
    for i in numb_str:
        numb += int(i)
    numb_str = str(numb)
print(numb)
