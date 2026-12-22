import random
peoples = ['A', 'B', 'C', 'D', 'E', 'F', 
           'Joe', 'G', 'H', 'I', 'J', 'K', 'L', 'O', 'P', 'Z']

all = 
eliminated = 0

random.shuffle(peoples)
print(peoples)

index_to_remove = 0 

while len(peoples) > 1:
    index_to_remove = (index_to_remove + all - 1) % len(peoples)
    print(f"Eliminated: {peoples.pop(index_to_remove)}")
    print(f"Remaining: {peoples}")