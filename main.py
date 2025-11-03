print("Here is a dictionary: ")
Dict = {'Codingal': 3, 'is': 2, 'the': 2, 'best': 3, 'for': 2, 'coding': 1}
print(Dict)

num = int(input("What number do you want to check the frequency of (1, 2, or 3)? "))
print("You're number is: ",  num)

count = 0

for key in Dict:
    if Dict[key] == num:
        count = count + 1
        
print("The frequency of the number is: ", str(count))