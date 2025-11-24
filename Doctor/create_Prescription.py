import os
from config_file_import import DATA_DIR
user_file = os.path.join(DATA_DIR, "create_Prescription.txt")
import datetime 
from id_generator import generate_id

def create_prescription():
    
    Pataint_Name = input("Enter pataint_Name: ")
    Pataint_Age = input("Enter pataint_Age: ")
    Pataint_Gender = input("Enter pataint_Gender: ")
    Pataint_Problem = input("Enter pataint_Problem: ")
    # print(f'Pataint name{Pataint_Name} Age {Pataint_Age} Gender {Pataint_Gender}')
    medichien =[]
    Patation_Id = generate_id(user_file,3)
    while True:
        
        Pataint_Mandecine = input('Enter Medichine: ')
        Pataint_Mandecine_dos = input('Enter the dos:')
        Pataint_Mandecine_time = input('Enter the medichine_time:')
        
        medichien.append(f'{Pataint_Mandecine} - {Pataint_Mandecine_dos} - {Pataint_Mandecine_time}')
        print('Your pataint madichine :',medichien)
        choce_On_Option = input('Do you add more > y/n? :')
        if choce_On_Option == 'n':
            break
        elif choce_On_Option == 'y':
            continue
        else :
            print('Invalid choce')
            break    
    date = datetime.date.today() 
    Test = [] 
    while True:
       
        Pataint_test = input('Enter pataint_test:')
        
        choce_On_Option = input('Do you add more  > y/n? :')
        if choce_On_Option == 'n':
            break
        elif choce_On_Option == 'y':
            continue
        else :
            print('Invalid choce')
            break  
          
    Test.append(Pataint_test)
    print('Your pataint madichine :',Test)
    advice = input('Enter Advice for Pataint ->')
    print('Patint advice->',advice)
    
    with open (user_file,'a')as f:
        f.write(f'ID:{Patation_Id} \n')
        f.write(f'Doctor name: Amirhamza{' '*30}')
        f.write(f'date:{date} \n')
      
        f.write(f'Pataint Info: {Pataint_Name} <-> Age:{Pataint_Age} <-> Gender:{Pataint_Gender}\n ')
        f.write(f'Problem:{Pataint_Problem}\n')
        # f.write(f'Pataint Medichines:{medichien}')
        for i, P_M in enumerate(medichien,1):
            f.write(f'Dos:{i}--> {P_M}\n')
        
        for i,P_T in enumerate(medichien,1):
            f.write(f'Test => {i}--> {P_T}\n')
        f.write(f"Advice => {advice}\n")
        f.write("*"*50 + "\n")
        print('ok Prescription successfully')
if __name__ == "__main__":
    create_prescription()
      
            
            