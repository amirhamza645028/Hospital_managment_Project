import os

def generate_id(db_file, digits=3):
    if not os.path.exists(db_file):
        return "1".zfill(digits)

    last_id = None
    with open(db_file, "r") as file:
        for line in file:
            if line.strip() and line[0].isdigit(): 
                last_id = line.split(" -- ")[0]
    
    if last_id is None:
        return "1".zfill(digits)

    new_id = int(last_id) + 1
    return str(new_id).zfill(digits)
