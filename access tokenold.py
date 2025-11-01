from jose import JWTError,jwt
from datetime import datetime,timedelta
#jwt config
SECRET_KEY = "123qwerty456asdf789zxcv0"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
#input

username=input("Enter your username:")
email = input("Enter your email:")
password = input("Enter you password:")

if username and email and password :
     #create access token
     expire = datetime.utcnow() + timedelta(minutes =ACCESS_TOKEN_EXPIRE_MINUTES)
     payload = {
          "sub":username,
          "email":email,
          "exp":expire
          }
     #generate token
     token = jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM )
     print("\n Access Token:")
     print(token)
else:
     print("x Invalid inpur all fields are required")
