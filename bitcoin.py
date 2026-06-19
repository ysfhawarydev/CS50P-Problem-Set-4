import requests
import sys


def main(  ) :
    
    try :
        response = requests.get( 'https://rest.coincap.io/v3/assets/bitcoin?apiKey=be6e9e4f4fe61443e98827b3794b8a58d05af991cf9c95e93cc1fcc7032393e8' )
        data = response.json( )
        amount = float( data[ 'data' ][ 'priceUsd' ] )

        if len( sys.argv ) == 2 :
            if isfloat( sys.argv[ 1 ] ) :
                print( f'${amount*float( sys.argv[ 1 ] ):,.4f}' )

            else :
                print( 'Command-line argument is not a number' )

        else :
            print( 'Missing command-line argument' )
    except requests.RequestException :
        print( 'Error' )

def isfloat( s ) :
    try :
        float( s )
        return True
    
    except ValueError :
        return False
    
if __name__ == '__main__' :
    main(  )