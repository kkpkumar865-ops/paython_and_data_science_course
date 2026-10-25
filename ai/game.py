import random as r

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

medium_lavel = r.sample(list(fruit_dict.items()), 6)
hard_lavel = r.sample(list(fruit_dict.items()), 10)

class Game:

    def __init__(self):
        self.score = 0

    def choose(self, data):
        self.data = data
        # print("pressNummber => ", self.data)
        print('/------------ WELCOME TO THE GAME -----------/')
        print("Please choose any number: ")
        print("Press 1 For Easy Lavel")
        print("Press 2 For Medium level ")
        print("Press 3 For Hard level ")
        print("")
        
        self.enter_number = int(input("Choose the level you want to play: "))
        if self.enter_number == 1:
            self.easy_lavel = r.sample(list(self.data.items()), 3)
            print("------ You selected Easy level ----")
            print("Remember the Fruits Name with their corresponding numbers : ")
            for key, val in self.easy_lavel:
                print(f"{val} {key}")
            print("  ")
            self.testEnter = input("Ready for test enter Yes/No : ")

            # print("self.easy_lavel => ", self.easy_lavel)

            fruit, number = r.choice(self.easy_lavel)
            # print("fruit => ", fruit)
            # print("number => ", number)

            if self.testEnter.lower() == "yes":
                self.answer = input(f"What was the number of {fruit}: ")
                # print("Getff", self.answer)
                if self.answer == str(number):
                    print("Correct answer !")
                    self.score +=1
                    print(f"You have earned {self.score} points")
                else:
                    print("Wrong answer! Try again.")

                

game_obj = Game()
game_obj.choose(fruit_dict)

