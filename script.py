n = int(input("Назовіть ціле число: "))

a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
