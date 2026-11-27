# To-Do List
tasks = []

# function
def add_task(name):  
    tasks.append({'name': name, 'done': False})
    return "Added!"


# loop
while True:  
    print("1.Add 2.Show 3.Done 4.Exit")
    c = input("Choose: ")

#if
    if c == "1":  
        print(add_task(input("Task: ")))
    elif c == "2":
        for t in tasks:
            print(t['name'], t['done'])
    elif c == "3":
        tasks[int(input("Number: ")) - 1]['done'] = True
    elif c == "4":
        break


#2: The Freedom of Choice
# Prog 2 - Money tracker
# By Patrick Rugabano


have = float(input("Money you have: "))
spent = []

def add_spend(name, amount):
    spent.append({'name': name, 'amount': amount})
    return "Added!"

while True:
    print("1.Spend 2.Show 3.Exit")
    c = input("Choose: ")

    if c == "1":
        name = input("What: ")
        amount = float(input("Cost: "))
        print(add_spend(name, amount))

    elif c == "2":
        total = 0
        for s in spent:
            print(s['name'], s['amount'])
            total = total + s['amount']
        left = have - total
        print("Have:", have)
        print("Spent:", total)
        print("Left:", left)
        if left < 0:
            print("You spent too much!")

    elif c == "3":
        break




