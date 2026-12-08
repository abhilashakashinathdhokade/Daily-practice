# Even or Odd Number List
numbers = [12, 7, 19, 24, 3, 10]
evens = []
odds = []

for n in numbers:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)

print("Even numbers:", evens)
print("Odd numbers:", odds)