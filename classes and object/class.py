class myclass:
    x = 5
    def __init__(self, *name):
        self.person = name
        
    def addision_information(self):
        print(f'{self.person} these are all the names we have')

fname = input('enter your first name: ')
sname = input('enter your second name: ')
p1 = myclass(fname,sname)
p1.addision_information()