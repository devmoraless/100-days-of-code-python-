import random as ran
word_list = [ "aardvark" , "baboon" , "camel" ]
ranword = (ran.choice(word_list)).lower()

print(ranword)
letter = input("Guess a letter").lower()
for i in ranword:
    if letter == i :
        print("right")
    else:
        print("wrong") 
        