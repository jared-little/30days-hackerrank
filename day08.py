# Enter your code here. Read input from STDIN. Print output to STDOUT

n = int(input())
phoneBook = {}
for line in range(n):
    entry = input()
    name, number = entry.split(' ')[0], entry.split(' ')[1]
    phoneBook[name] = number

while input():
    name = input()
    print(name)
    # if name in phoneBook:
    #     print(f"{name}={phoneBook[name]}")
    # else: print("Not found")
