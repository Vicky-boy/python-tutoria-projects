def greeting_function(*name):
    if len(name)<=2:
        print('good day',name[0],'and',name[1])

    else:
        print('good day',name)

greeting_function('victor','john')