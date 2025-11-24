from Doctor.Doctor import Doctor_Option
from Manager.All_medichine import All_medichine
import getpass

class User:
    def __init__(self,username,role):
        self.username = username
        self.role = role
    
    def show_menu(self):
        print(f'\n - Hello mr. {self.username} _ {self.role}')
        if  self.role.lower() == "manager":#aei khane lower() method ta koz kore nakn?
            Manager(self.username,role=None).start_manager()
        elif self.role == "doctor":
            Doctor(self.username,role=None).start_doctor()
        else: print("Invalid Role")  
    # Login System
class LogIn_System:
    def __init__(self,user_file = 'Data/user.txt'):
        self.user_file = user_file
    
    def login(self):
        username = input('Enter Your username :')
        password = getpass.getpass('Enter Your PassWord:')
        with open(self.user_file,'r') as f:
            for line in f:
                user,pw,role = line.strip().split(',')
                if username == user and password == pw:
                    return User(username,role)
        print('Invalid User name')
        return None
    # Manager Managment
class Manager(User):
    def __init__(self,username,role):
        super().__init__(username,role)
        
    def start_manager(self):
        All_medichine()
                
            
    # Doctor
class Doctor(User):
    def __init__(self,username,role):
      super().__init__(username,role)
      
    def start_doctor(self):  
      Doctor_Option()

if __name__ == "__main__":
    sysstem = LogIn_System()
    UserPdNm = sysstem.login()
    if UserPdNm:
        UserPdNm.show_menu()# acchha eta call User().show_menu() aei vabe hobe na?
if __name__ != '__main__':
    print(' optioon call deoya jabe')