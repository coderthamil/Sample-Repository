class Maths:
     def __init__(self,a,b):
          self.a=a
          self.b=b
     def add(self):
          return self.a+self.b
     def  mult(self):
          return self.a*self.b

Calculate = Maths(75,15)
result1=Calculate.add()
result=Calculate.mult()

print(f"The result is {Calculate.a} + {Calculate.b} is: {result1}")


'''class ClassName:
    # 1. THE CONSTRUCTOR (Initializer)
    # This runs automatically when you create an object.
    # It sets up the object's unique data (attributes).
    def __init__(self, parameter1, parameter2):
        self.attribute1 = parameter1  # Attaches parameter1 to the object instance
        self.attribute2 = parameter2  # Attaches parameter2 to the object instance
        
    # 2. INSTANCE METHOD (Action)
    # This defines an action the object can perform.
    # It uses 'self' to access the object's unique data.
    def method_name(self):
        # Accessing the object's attributes:
        result = self.attribute1 + self.attribute2
        return result

# --- Usage ---

# 3. CREATE THE OBJECT (Instantiation)
# This executes the __init__ method, passing the values.
variable_name = ClassName(value1, value2)

# 4. CALL THE METHOD (Operation)
# The object executes the action defined by the method.
output = variable_name.method_name()

# 5. RESULT
print(output)'''
