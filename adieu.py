import inflect
p = inflect.engine()

names = []

while True :

    try :
        adieu = input( 'Name: ' )
        names.append( adieu )

    except EOFError :
        print( '' )
        break

print( 'Adieu, adieu, to', p.join( names ) )