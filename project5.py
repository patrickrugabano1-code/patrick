def check_list(numbers):
    total = 0
    for n in numbers:
        total += n
    if total > 50:
        print("Big total")
    else:
        print("Small total")
    print(total)

my_list = [10, 20, 30]
check_list(my_list)

#dictionary
def check_dict(devices):
    for name in devices:
        print(name, devices[name])
    if "Router" in devices:
        print("Router found")

my_dict = {"Router": "192.168.18.1", "PC": "192.168.18.171"}
check_dict(my_dict)

#sting as sequence
def check_string(word):
    for letter in word:
        print(letter)
    if len(word) > 5:
        print("Long word")

check_string("hello")


#fix list
db_return = ['Susan James', 'sjames@bigcompany.com', '212-555-1234', 'VP Technical Services', 25000]

print(db_return[0])
print(db_return[3])
print(db_return[1])
print(db_return[2])
print(db_return[4])

#Refactored Dictionary
db_return = {
  'cust_name': 'Susan James',
  'email': 'sjames@bigcompany.com',
  'phone': '212-555-1234',
  'title': 'VP Technical Services',
  'total_users': 25000
}

print(db_return['cust_name'])
print(db_return['title'])
print(db_return['email'])
print(db_return['phone'])
print(db_return['total_users'])