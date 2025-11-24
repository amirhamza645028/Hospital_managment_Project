import os
from config_file_import import DATA_DIR
user_file = os.path.join(DATA_DIR, "Add_medichine.txt")
# Medichine id
from id_generator import generate_id
from .medichine_sales_record import Add_medichine_sales_record,view_medichine_sales_record
from .patation_serial import add_patation_serial,view_all_Serial

def All_medichine():
    while True:  # main menu loop
        print("******************************************")
        print('1 -> Add new medicine')
        print('2 -> View all medicine')
        print('3 -> Add serial')
        print('4 -> View all serial')
        print("5 -> Add medicine sales record")
        print("6 -> View all medicine sales records")
        print("7 -> Exit")
        print("******************************************")

        choice_Option = input('Please choose Option (1-7): ')

        if choice_Option == '1':
            Add_medichine()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '2':
            view_all_medichine()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '3':
            add_patation_serial()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '4':
            view_all_Serial()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '5':
            Add_medichine_sales_record()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '6':
            view_medichine_sales_record()
            back = input("You want go any option (y/n)? : ")
            if back.lower() == 'n':
                break
            else:
                continue

        elif choice_Option == '7':
            print("Exiting Menu...")
            break

        else:
            print("Invalid choice!")

medichine_id = generate_id(user_file,3)       
def Add_medichine():
    
    while True:
        madichine_name = input('Add name of medichine:')
        madichine_price = input('Add name of price:')
        madichine_quantity = input('Add name of quantity:')
        add_more = input('Add More Medichine y/n? :')
     
        with open(user_file,'a') as add:
            
            add.write(f'\n{medichine_id} -- Name: {madichine_name} -> Price: {madichine_price} -> Pices: {madichine_quantity}')
        if add_more == 'n':
            break
        elif add_more == 'y':
            continue
        else :
            print('Invalid choce')
            break    
def view_all_medichine():
     
        try:
            with open(user_file, "r") as f:
                for line in f:
                    medichine = [x.strip() for x in line.strip().split(',')]
                    print(f"{medichine} pcs")
        except FileNotFoundError:
            print(" No medicines found!")
        except ValueError:
            print(" No value found!")
            
if __name__ == '__main__':
    All_medichine()
