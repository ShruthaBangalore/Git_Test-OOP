#Classes are the base frameowrk for constructing objects

class Sport:
    #Class Variables are variables that you can set equal to values in the class, and can just access through the class instead of the instance of class. 

    is_Sport = True
    NumofSports = 0

    def __init__(self, name, player, difficulty, elo):
        self.name = name
        self.player = player
        self.difficulty = difficulty
        self.elo = elo
        #YOu can also perform any code within the box, and since this block is executed when you create an object the num of sports works that way. 
        Sport.NumofSports +=1 

    def play(self):
        print(f"You are now playing {self.name}")

    def watch(self):
        print(f"You are watching{self.player} play {self.name}")

    def descriibe(self):
        print(f"{self.name} is a poplar sport, and the most popular player is {self.player}, usually playing this sport you need an elo of {self.elo}")

#Inheritance
#here, you're basically reusing class code for different classes, this means that you can have a mega class, and have sub classes inherit attributes and constructors and functions. much like a Child(Parent)
#Example:

class friends():
    def __init__(self, name, grade, unc):
        self.name = name 
        self.grade = grade 
        self.is_unc = unc

    def introduce(self):
        print(f"Hello my name is {self.name}, and I'm currently in {self.grade} grade.")

    def unc(self):
        if self.is_unc:
            print("I am an Unc")
        else:
            print("I'm not an Unc")

#This is a Child class that will inherit from the parent class

class roomates(friends):
    def speak(self):
        print(f"My name is {self.name} and i'm a Roomate")
    #See how i'm accessing the name attribute, though i don't have that framework built in roomates()? That's becase it inherited it from the Original Friends one. 

