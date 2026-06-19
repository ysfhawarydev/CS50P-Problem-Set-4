import random

while True :
    level = input( 'Level: ' )

    if level.isdigit() and int( level ) > 0 :
        secret = random.randint( 1 , int( level ) )
        break
    
    else :
        continue

while True :
    guess = input( 'Guess: ' )

    if guess.isdigit() :
        if int( guess ) > secret :
            print( 'Too large!' )

        elif int( guess ) < secret :
            print( 'Too small!' )

        elif int( guess ) == secret :
            print( 'Just right!' )
            break
        
    else :
        continue