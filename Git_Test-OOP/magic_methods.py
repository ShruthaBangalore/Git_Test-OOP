#Dunder Methods(MagiC Methods):  these are methods used by devs to customize the behavior of objects


#Constructing a Class

class Food():
    def __init__(self, name, type, calories):
        self.name = name
        self.type = type
        self.calories = calories
    #This is technically the first dunder, it's an initialization command used to set object's attributes equal to itself.

    def __str__(self):
        return f"The Dish is {self.name} and it is {self.type} and typically contains {self.calories} Calories"
    #This is basically a dunder that instaed of returning the object memory location when printed, returns anything you want.

    def __eq__(self, dish):
        return self.name == dish.name or self.type == dish.type
    #This is another return dunder, that deals with you printing whether objects "equal" eachother

    def __lt__(self, dish):
        return self.calories < dish.calories
    #Again, return dunder, dealing with comparing values specifically less than

    def __gt__(self, dish):
        return self.calories > dish.calories
    #Same here, except this time greater than

    def __add__(self, dish):
        return self.calories + dish.calories
    #Again, same kind of thinking here, except you're adding values in the print line with objects. 

    def __contains__(self, keyword):
        return keyword in self.name or keyword in self.type
    #This dunder works specially, when you use the "in" keyword in the print box, and checks if its in an attribute. 

    def __getitem__(self, key):
        if key == "name":
            return self.name
        elif key == "secret":
            return "You've Discovered the Secret Good Job:"
    #This dunder is also different, in that it works like indexing something. You call forth an object and can index, to check if that's in your attribtue list. 

# Keep in mind, that the "self.xyz" is just an attribute, and can be treated like a variable, the way it is done so in the "__str__" function part.

#Constructing objects

dish1 = Food("Shawarma", "Middle Eastern", 560) #Using __init__
dish2 = Food("Dolma", "Middle Eastern", 250)
dish3 = Food("Garlic Naan", "Indian", 120)

print(dish2) #Using __str__
print(dish1 == dish2) #Using __eq__
print(dish1 < dish2)  #Using __lt__
print(dish2 > dish3)  #Using __gt__
print(dish1 + dish3)  #Using __add__
print("Garlic" in dish3) #Using __contains__
print(dish1["name"]) #Using __getitem__
print(dish3["secret"])

