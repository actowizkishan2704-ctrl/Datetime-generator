#task 1 : make folder with alphabet A-Z. per folder make 9 folder with that particular alphabet. inside per folder make
#         3 file 1. HTML, 2. TEXT, 3. JSON and store data inside that file.
#task 2 : after created folder make 3 new folder with particular file type and move file inside that particular folder.

import os
import string
import shutil
from datetime import datetime

for alpha in string.ascii_uppercase:
    for number in range(10):

        subfolder = f"{alpha}{number}"

        
        folder_path = os.path.join(alpha, subfolder)# use to combine the path-->os.path.join
        os.makedirs(folder_path, exist_ok=True)# createted sub dir in directory

        
        html_dir = os.path.join(folder_path, "html")# created inner folder and join with subfolder 
        json_dir = os.path.join(folder_path, "json")
        txt_dir  = os.path.join(folder_path, "txt")

        os.makedirs(html_dir, exist_ok=True)# created actual folder like html , json, txt
        os.makedirs(json_dir, exist_ok=True)
        os.makedirs(txt_dir, exist_ok=True)

        
        html_file = f"{subfolder}.html"# in this created the subfolder like A0.hmtl,A.txt,A0.json
        json_file = f"{subfolder}.json"
        txt_file  = f"{subfolder}.txt"

        create_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        
        for file in [html_file, json_file, txt_file]:
            with open(file, "w") as f:
                f.write(f"this file is created at : {create_time}\n")

        
        file_map = {
            html_file: html_dir,
            json_file: json_dir,### this work like key value pair like "A0.html": "A/A0/html", "A0.json": "A/A0/json","A0.txt":  "A/A0/txt"
            txt_file: txt_dir
        }

        for file, destination_folder in file_map.items():

            if os.path.exists(file):
                destination = os.path.join(destination_folder, file)

                shutil.move(file, destination)

                move_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                with open(destination, "a") as f:
                    f.write(f"Moved at: {move_time}\n")