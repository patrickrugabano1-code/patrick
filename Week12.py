shopping_cart= ["mango", "kiwi", "tomato", "apple"]
print(shopping_cart)

#Print the cart length using len().
print(len(shopping_cart))

#Print specific cart items using indexing
print(shopping_cart[0])
print(shopping_cart[1])
print(shopping_cart[2])

#add new item to the cart using append().
shopping_cart.append("orange")

#Insert a new item at a specific position using insert(). The syntax for insert is below
shopping_cart.insert(3,"apple")
print(shopping_cart)

#Count how many times a specific item appears (e.g., "apple" in a shopping cart)
print(shopping_cart.count("tomato"))

# Remove an item from the cart (e.g., "expired product").

shopping_cart.remove("mango")
print(shopping_cart)

#Sort your cart. What was the outcome
shopping_cart.sort()
print(shopping_cart)

#Reverse the cart to show the last item added first.
shopping_cart.reverse()
print(shopping_cart)

shopping_cart["kiwi", "tomato", "apple", "orange" ]

#create an inventory dict

shopping_cart={ 

"apple": 10,
"bananas": 15,
"orange": 8
}

#Print a specific item’s stock level using its key
print(shopping_cart.keys())

shopping_cart("grapes")


#Update existing stock quantities 
shopping_cart["score"]=20
shopping_cart["level"]=200
shopping_cart["level"]+=50
print(shopping_cart)





#Use keys() and values() to display inventory details
print(shopping_cart.keys())
print(shopping_cart.values())

#Create a for loop to print over the keys in your dictionary.

for cart in shopping_cart.keys():
    print(cart)

#Create a for loop to print the values in your dictionary

for values in shopping_cart.values():
    print(values)



