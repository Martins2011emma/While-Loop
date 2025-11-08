no = int(input("Enter a number: "))
sum = 0

value = no
while value > 0:
    digit = value % 10
    sum += digit ** 3
    value //= 10

    if no == sum:
     print(no,"is an Armstrong number.")
else:
     print(no,"is not an Armstrong number.")