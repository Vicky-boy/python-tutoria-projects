print('creat an account')

class signin:
    def credentials(self, name , password):
        self.name = name
        self.password = password
        

        print('your account is created \nlogin now')
        

class signup (signin):
    def credentials(self , name , password):
        self.name = name
        self.password = password

    def auth(self):
        if signin.name == signup.name and signin.password == signup.password :
            print('welcome to your account')

        else:
            print('invalid input')


signin = signin()
ur_name = input('input username: ')
ur_password = input('input password: ')
signin.credentials(ur_name, ur_password)

signup = signup()
ur_name = input('input username: ')
ur_password = input('input password: ')
signup.credentials(ur_name, ur_password)

signup.auth() 