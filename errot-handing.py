import sys
randomList= ['a','0','2']

for entry in randomList:
     try:
          print("The entry is",entry)
          r =1/int(entry)
          break
     except:
          print("OOps!",sys.exc_info()[0],"occured")
          print("next entry")
          print()
print("the reciprocal of",entry,"is",r)

def calculate_division(numerator, denominator):
    #Attempts division and handles the ZeroDivisionError gracefully.
    
    print(f"\nAttempting division: {numerator} / {denominator}")
    
    try:
        # The 'try' block contains the operation that might fail
        result = numerator / denominator
        
    except ZeroDivisionError:
        # The 'except' block catches the specific error
        print("EXCEPTION HANDLED: Division by zero is not allowed.")
        return "UNDEFINED" # Return a safe, descriptive value instead of crashing
        
    except TypeError:
        # A bonus: handles non-numeric input (e.g., 1 / 'a')
        print("EXCEPTION HANDLED: Inputs must be numbers.")
        return "INVALID INPUT"
        
    else:
        # The 'else' block runs only if the division was successful
        print("SUCCESS: Division completed.")
        return result

# --- Execution ---

# 1. Expected Failure (1 / 0)
result_a = calculate_division(1, 0)
print(f"Result A: {result_a}") 

# 2. Expected Success (10 / 2)
result_b = calculate_division(10, 2)
print(f"Result B: {result_b}")

# 3. Expected Failure (Type Error)
result_c = calculate_division(5, "five")
print(f"Result C: {result_c}")
