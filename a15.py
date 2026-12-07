# Reduce Function

from functools import reduce

nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)

print("numbers:", nums)
print("sum:", total)