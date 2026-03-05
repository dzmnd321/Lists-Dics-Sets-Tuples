import random

numbers = []

for i in range(1000):
    num=random.randint(1,1000)
    numbers.append(num)
    print(numbers)
    print("length:", len(numbers))
    print("Counter:", numbers.count(10))
    print("Sums up:", sum(numbers))
    
    numbers.sort()
    print("Sorted:")
    print(numbers)