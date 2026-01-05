starting = int(input("Enter the starting number of the range: "))
ending = int(input("Enter the ending number of the range: "))
print("Prime numbers between", starting, "and", ending, "are:")
for num in range(starting, ending + 1):
    if num > 1:
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                break
        else:
            print(num, end=",")