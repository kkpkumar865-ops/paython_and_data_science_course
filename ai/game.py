import random as r
import os

fruit_dict = {
    "Apple":2, 
    "Orange":1, 
    "Watermelon":6, 
    "Banana":5, 
    "Mango":4, 
    "Strawberry":8,
    "Grape":10,
    "Papaya":9,
    "Kiwi":3,
    "Pineapple":7
}


class Game:

    def __init__(self):
        self.score = 0

    def clear_terminal(self):
        if os.name == 'nt':
            _=os.system("cls")

    def chooseLavel(self, lavel, lavelType):
        self.select_lavel = r.sample(list(self.data.items()), lavel)
        self.type_lavel = lavelType
        print(f"------ You selected {self.type_lavel} level ----")
        print("Remember the Fruits Name with their corresponding numbers : ")
        for key, val in self.select_lavel:
            print(f"{val} {key}")
        print("  ")
        self.testEnter = input("Ready for test enter Yes/No : ")
        fruit, number = r.choice(self.select_lavel)

        if self.testEnter.lower() == "yes":
            self.clear_terminal()
            self.answer = input(f"What was the number of {fruit}: ")
            if self.answer == str(number):
                print("Correct answer !")
                self.score +=1
                print(f"You have earned {self.score} points")
                print(" ")
                self.play_continue = int(input("Press 1 to continue or 2 to exit: "))
                print(" ")
                while True:
                    if self.play_continue == 1:
                        self.repeatLavel()
                    elif self.play_continue == 2:
                        print("Thanks !!")
                        break
                    # else:
                    #     print("Invalid Input")
                    #     break
            else:
                print("Wrong answer! Try again.")
                print(" ")
                self.play_continue = int(input("Press 1 to continue or 2 to exit: "))
                print(" ")
                self.repeatLavel()
        elif self.testEnter.lower() == "no":
            print("You are exit the game")
        else:
            print("Wrong keyword type only yes/no")

    # This function use for lavel repeat
    def repeatLavel(self):
        self.lavel = int(input("Choose the level you want to play: "))
        if self.lavel == 1:
            self.chooseLavel(3, "Easy")
        elif self.lavel == 2:
            self.chooseLavel(6, "Medium")
        elif self.lavel == 3:
            self.chooseLavel(10, "Hard")
        else:
            print("Enter Wrong number try again")


    def choose(self, data):
        self.data = data
        print('/------------ WELCOME TO THE GAME -----------/')
        print("Please choose any number: ")
        print("Press 1 For Easy Lavel")
        print("Press 2 For Medium level ")
        print("Press 3 For Hard level ")
        print("")
        self.repeatLavel()


game_obj = Game()
game_obj.choose(fruit_dict)
