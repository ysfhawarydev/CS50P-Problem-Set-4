from pyfiglet import Figlet
from sys import argv, exit
import random

figlet = Figlet()

if len( argv ) == 1 :
    randomFont = random.choice( figlet.getFonts() )
    figlet.setFont( font = randomFont )
    s = input( 'Input: ' )
    print( figlet.renderText( s ) )

elif len( argv ) == 3 :

    if argv[ 1 ] in ( '-f' , '--font' ) and argv[ 2 ] in figlet.getFonts() :
        f = argv[ 2 ]
        figlet.setFont( font = f )
        s = input( 'Input: ' )
        print( 'Output: ' )
        print( figlet.renderText( s ) )

    else :
        exit( 'Invalid Usage' )

else :
    exit( 'Invalid Usage' )