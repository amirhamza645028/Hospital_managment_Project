from .create_Prescription import create_prescription
from .Check_Patation import Check_Patation,view_previous_All_records
def Doctor_Option():
    print("*********************************")
    print('1-> Add new Prescription')
    print('2-> Past record of Patation ')
    print( "3-> All Patation's Prescription ")
    print('4-> Something:')
    print("*********************************")
    choice_Option = input('Pleace choice Option-- 1/2/3/4:')
    if choice_Option == '1':
       create_prescription()
    elif choice_Option == '2':
       Check_Patation()
    elif choice_Option == '3':
       view_previous_All_records()
    elif choice_Option == '4':
       pass

if __name__ == '__main__':
   Doctor_Option()        