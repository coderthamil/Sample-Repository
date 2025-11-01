import os

location=r"C:\Users\Senth\Desktop\python"

filename="test.txt"

fullpath=os.path.join(location,filename)

try:
     with open(fullpath,'a') as f:
          f.write("This file is created in python. ")
     print("file creaed successfully")
except FileNotFoundError:
     print(f"Error: the directory {fullpath}' does not exist.")

except Exception as e:
     print(f"Critical Error: Failed to create file due to an unexpected issue:{e}")
