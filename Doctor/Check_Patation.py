import os
from config_file_import import DATA_DIR
user_file = os.path.join(DATA_DIR, "create_Prescription.txt")
def Check_Patation():
   
    Find_Pataion_by_name = input('Enter Name of Patation :-> ')
    Find_Pataion_by_ID = input('Enter Id of Patation:-> ')
    found =  False
    with open(user_file,'r') as Find:
       for line in Find:
           if Find_Pataion_by_name.lower() and Find_Pataion_by_ID.lower() in line.lower():
                 found =  True
                 print(line.strip())
    if not found:
        print("FIle is not fund man")
        
def view_previous_All_records():
    print("\n--- Patient Records ---")
    with open(user_file, "r") as f:#aei khane vul ache hoy to 
        data = f.read()
        print(data)
if __name__ == "__main__":        
  Check_Patation()  
#  view_previous_records()      