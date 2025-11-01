import os

print(f"File search location: {os.getcwd()}")

# FIX: Added 'r' before the path string.
try:
    f = open(r"C:\Users\Senth\Desktop\python\demo.txt", mode='r')
    print("SUCCESS: File opened for reading.")
    f.close()
    
except FileNotFoundError:
    # If this still fails, the path is correct, but the file doesn't exist there.
    print("\nFATAL ERROR: The path is correct, but 'demo.txt' is missing from that exact location.")
    
except Exception as e:
    print(f"An unexpected error occurred: {e}")
