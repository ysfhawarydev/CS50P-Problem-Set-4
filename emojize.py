import emoji

userEmoji = input( 'Input: ' ).strip()

if userEmoji in ( ':thumbs_up:' , ':thumbsup:' ) :
    print( emoji.emojize( 'Output: :thumbs_up:' ) )

elif userEmoji == ':earth_africa:' :
    print( emoji.emojize( 'Output: hello, :globe_showing_Europe-Africa:' ) )

elif userEmoji == ':earth_americas:' :
    print( emoji.emojize( 'Output: hello, :globe_showing_Americas:' ) )

elif userEmoji == ':earth_asia:' :
    print( emoji.emojize( 'Output : hello, :globe_showing_Asia-Australia:' ) )

else :
    print( 'Try again' )