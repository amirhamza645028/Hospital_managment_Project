import os
from config_file_import import DATA_DIR
user_file = os.path.join(DATA_DIR, "create_Prescription.txt")

def Patation_past_rec():
     with open(user_file,'r') as file:
        All_data = file.read() 
        print(f'Here is all data \n{All_data}')
Patation_past_rec()       
