favourite_pizza =['beef','chesse','chicken']
friends_pizza= favourite_pizza[:]#copy of the list
friends_pizza.append('mushroom')#add a new pizza to the friends list
favourite_pizza.append('pepperoni')#add a new pizza to the original list
#prove that the two lists are different
print('my favourite foods are:')
print(favourite_pizza)
print('\nmy friends favourite foods are:')
print(friends_pizza)