# program1 

def get_message(name):
    
    return "Hello " + name

def save_to_file(filename, text):
    
    with open(filename, 'w') as f:
        f.write(text)

# main
user_name = input("Enter name: ")
msg = get_message(user_name)
print(msg)
save_to_file("hello.txt", msg)
print("Saved to hello.txt")



# program2 - calculator

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

# main
x = int(input("Enter number 1: "))
y = int(input("Enter number 2: "))

print("Add:", add(x, y))
print("Multiply:", multiply(x, y))



# Make a box around text
def box_me_in(input_text, box_char='*'):
    box_length = len(input_text) + 4
    output = box_char * box_length + "\n"
    output += box_char + " " + input_text + " " + box_char + "\n"
    output += box_char * box_length + "\n"
    return output  

if __name__ == "__main__":
    user_input = "Hello world"
    print(box_me_in(user_input))  # FIX 2

    if input("Output to file? (y/n) > ").lower() == 'y':
        with open('boxmein.txt', 'w') as output_file:  # FIX 3 was 'r'
            output_file.write(box_me_in(user_input))
            print("A copy is in boxmein.txt")