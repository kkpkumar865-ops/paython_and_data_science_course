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

easy_lavel = r.sample(list(fruit_dict.items()), 3)
medium_lavel = r.sample(list(fruit_dict.items()), 6)
hard_lavel = r.sample(list(fruit_dict.items()), 10)


print("Dict of fruit => ", fruit_dict)
print("Random Value => ", medium_lavel)


# class Game:
#     def 