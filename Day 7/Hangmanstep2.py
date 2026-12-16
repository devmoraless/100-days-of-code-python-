import random as ran
word_list = [ "aardvark" , "baboon" , "camel" ]
placeholder = ""
ranword = (ran.choice(word_list)).lower()
print(ranword)

word_lenght = len(ranword)

for position in range(word_lenght):
    placeholder += "_"
 
print(placeholder)
correct_word = []
lives = 6
gameover = True
while gameover:
    display = ""
    guess = input("Guess a word").lower()
    for letter in ranword:
        if letter == guess:
            display += letter
            correct_word.append(guess)
            
        elif letter in correct_word:
            display += letter
        else:
            display += "_"
            
    print(display)
              

    if guess not in ranword:
        lives -=1
        if lives == 0:
            gameover = True
            print("You lose")
        print(lives)  
    
    if "_" not in display:
        gameover = True
        print("You win!")
                   