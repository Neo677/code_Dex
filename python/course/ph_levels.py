ph = (int)(input('wich Ph you want to test between 0 and 14 ? '))

if ph > 7:
    print('basic')
elif ph < 7:
    print('acidic')
else:
    print('neutral')