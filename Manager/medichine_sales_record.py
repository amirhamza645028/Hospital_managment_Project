import os
import datetime 
from config_file_import import DATA_DIR
user_file = os.path.join(DATA_DIR, "Sale_Medichine.txt")
def Add_medichine_sales_record():
    medichine_sale_Time = datetime.date.today()
    while True:
        madichine_name = input('sale medichine name:')
        madichine_price = input('sale medichine price:')
        madichine_quantity = input('How many sales-(quantity):')
        add_more = input('Add More Medichine y/n? :')
     
        with open(user_file,'a') as add:
            
            add.write(f'\n -- Name: {madichine_name} -> Price: {madichine_price} -> Pices: {madichine_quantity} sale_Time{medichine_sale_Time}')
        if add_more == 'n':
            break
        elif add_more == 'y':
            continue
        else :
            print('Invalid choce')
            break     # file e pathabo 'a' diye sales gula
def view_medichine_sales_record():
      try:
            with open(user_file, "r") as f:
                for line in f:
                    medichine = [x.strip() for x in line.strip().split(',')]
                    print(f"{medichine} pcs")
      except FileNotFoundError:
             print(" No medicines found!")
      except ValueError:
            print(" No value found!")
