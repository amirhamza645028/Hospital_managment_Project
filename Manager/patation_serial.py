import os
import uuid
import datetime
from config_file_import import DATA_DIR

patation_db_file = os.path.join(DATA_DIR, "patation_serial.txt")

def add_patation_serial():
    while True:
        patation_name = input('Enter the patation Name:')
        if patation_name.lower() == 'off':
            break
        
        doctor_name = input('Enter the doctor Name:')
        serial_date = datetime.date.today()

     
        patient_id = str(uuid.uuid4())

        with open(patation_db_file, 'a') as serial:
            serial.write(f'{patient_id} -- {patation_name} -- {doctor_name} -- {serial_date}\n')

        print(f"Serial Added Successfully! Patient ID → {patient_id}")


def view_all_Serial():
    try:
        with open(patation_db_file, 'r') as view:
            for line in view:
                print(line.strip())
    except FileNotFoundError:
        print('File not found')

if __name__ == '__main__':
    patation_serial()
    view_all_Serial()
