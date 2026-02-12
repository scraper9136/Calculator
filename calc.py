Calculator=input("Enter the calculation:")

numbers = []
operators = []
num = ''

for c in Calculator:
    if c>='0' and c<= '9' or c == '.':
        num = num + c
    else:
        numbers.append(float(num))
        operators.append(c)
        num = ''
numbers.append(float(num))

i=0
while i < len(operators):
    if operators[i] == '*' :
        numbers[i] = numbers[i] * numbers[i+1]
        numbers.pop(i+1)
        operators.pop(i)
    elif operators[i] == '/' :
        numbers[i] = numbers[i] / numbers[i+1]
        numbers.pop(i+1)
        operators.pop(i)
    else:        i = i + 1

    ans = numbers[0]
for i in range(len(operators)):
    if operators[i] == '+' :
        ans = ans + numbers[i+1]
    else:
        ans = ans - numbers[i+1]

print(ans)


