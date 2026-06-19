import random

def main(  ) :
    level = getLevel(  )
    generateInteger( level )

def getLevel(  ) :
    while True :
        try :
            level = int( input( 'Level: ' ) )

            if level in [ 1 , 2 , 3 ] :
                return level
            
        except ValueError :
            pass
    
def generateInteger( level ) :
    score = 0

    if level == 1 :
        low , high = 0 , 9

    elif level == 2 :
        low , high = 10 , 99

    else :
        low , high = 100 , 999

    for i in range( 10 ) :
        x = random.randint( low , high )
        y = random.randint( low , high )
        count = 0

        while count < 3 :
            try :
                ans = input( f'{ x } + { y } = ' )

                if int( ans ) == x + y :
                    score += 1
                    break

                else :
                    print( 'EEE' )
                    count += 1

            except ValueError :
                print( 'EEE' )
                count += 1

        if count == 3 :
            print( f'{ x } + { y } =' , x + y )

    print( 'Score:' , score )

if __name__ == '__main__' :
    main(  )