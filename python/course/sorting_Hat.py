
gryffindor = 0
Ravenclaw = 0
Hufflepuff = 0
Slytherin = 0

print("Q1) Do you like Dawn or Dusk?\n"
      "1) Dawn\n"
      "2) Dusk\n")

answer_one = int(input("Your response 1 / 2 ? "))

if answer_one == 1:
    gryffindor += 1
    Ravenclaw += 1
elif answer_one == 2:
    Hufflepuff += 1
    Slytherin += 1
else:
    print("Wrong input.")

print('Q2) When I’m dead, I want people to remember me as:\n' 
      '1) The Good\n 2) The Great\n 3) The Wise\n 4) The Bold\n')
answer_two = int(input('Your response 1 / 2 / 3 / 4? '))

if answer_two == 1:
    Hufflepuff += 2
elif answer_two == 2:
    Slytherin += 2
elif answer_two == 3:
    Ravenclaw += 2
elif answer_two == 4:
    gryffindor += 2
else:
    print('Wrong input.')

print('Q3) Which kind of instrument most pleases your ear?\n'
      '1) The violin\n 2) The trumpet\n 3) The piano\n 4) The drum\n')
answer_two = int(input('Your response 1 / 2 / 3 / 4? '))

if answer_two == 1:
    Slytherin += 4
elif answer_two == 2:
    Hufflepuff += 4
elif answer_two == 3:
    Ravenclaw += 4
elif answer_two == 4:
    gryffindor += 4
else:
    print('Wrong input.')

print(Hufflepuff, Slytherin, Ravenclaw, gryffindor)

houses = {
    "gryffindor": gryffindor,
    "Ravenclaw": Ravenclaw,
    "Hufflepuff": Hufflepuff,
    "Slytherin": Slytherin
}

winner = max(houses, key=houses.get)

print('the winner of the 4 houses is ', winner)


import random

random.randint