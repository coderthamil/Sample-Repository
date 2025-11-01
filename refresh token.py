from jose import JWTError, jwt
from datetime import datetime, timedelta, UTC
from typing import Dict, Any

# --- JWT CONFIGURATION ---
SECRET_KEY = "123qwerty456asdf789zxcv0"
ALGORITHM = "HS256"

# Define two separate expiries for the two tokens
ACCESS_TOKEN_EXPIRE_MINUTES = 5   # Short-lived (The token used for protected resources)
REFRESH_TOKEN_EXPIRE_MINUTES = 60 # Long-lived (The token used ONLY to get a new Access Token)

# --- CORE TOKEN HELPER FUNCTION ---
def create_token(
    username: str, 
    email: str, 
    token_type: str, 
    minutes: int
) -> str:
    """Helper function to create either an Access or Refresh token with a specific type and expiry."""
    
    current_time = datetime.now(UTC) 
    expire_time = current_time + timedelta(minutes=minutes)
    
    # 1. Define Payload (Claims)
    payload: Dict[str, Any] = {
        "sub": username,      # Subject (User ID/Username)
        "email": email,       # Custom claim
        "type": token_type,   # CRITICAL: Differentiates the token type ('access' or 'refresh')
        "exp": expire_time,
        "iat": current_time
    }
    
    # 2. Encode and Return
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

# --- USER INPUT ---

print("--- Dual Token Creation Demo ---")

# Use robust input handling
while True:
    username = input("Enter your username: ").strip()
    email = input("Enter your email: ").strip()
    password = input("Enter your password: ").strip() 

    if username and email and password:
        break
    else:
        print("\n❌ Invalid input. All fields are required and cannot be blank. Try again.")

# --- TOKEN GENERATION ---

print("\n--- Generating Tokens ---")

# 1. Generate the short-lived ACCESS Token
access_token = create_token(
    username, 
    email, 
    "access", 
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# 2. Generate the long-lived REFRESH Token
refresh_token = create_token(
    username, 
    email, 
    "refresh", 
    REFRESH_TOKEN_EXPIRE_MINUTES
)

print(f"✅ Access Token (Expires in {ACCESS_TOKEN_EXPIRE_MINUTES} min):")
print(access_token)
print("\n🔑 Refresh Token (Long-lived):")
print(refresh_token)

# --- TOKEN DECODING DEMO ---

print("\n--- Verification Demo (Access Token) ---")
try:
    # Decode the Access Token payload
    decoded_access_payload = jwt.decode(
        access_token, 
        SECRET_KEY, 
        algorithms=[ALGORITHM]
    )
    
    # Verify it is an 'access' token
    if decoded_access_payload.get("type") != "access":
        raise JWTError("Token type verification failed: Expected 'access'")
    
    exp_time_decoded = datetime.fromtimestamp(decoded_access_payload.get("exp"), tz=UTC) 
    
    print(f"Type: {decoded_access_payload.get('type')}")
    print(f"Subject: {decoded_access_payload.get('sub')}")
    print(f"Access Token Expires: {exp_time_decoded}")
    
except JWTError as e:
    print(f"Access Token Verification Failed: {e}")

print("\n--- Verification Demo (Refresh Token) ---")
try:
    # Decode the Refresh Token payload
    decoded_refresh_payload = jwt.decode(
        refresh_token, 
        SECRET_KEY, 
        algorithms=[ALGORITHM]
    )
    
    # Verify it is a 'refresh' token
    if decoded_refresh_payload.get("type") != "refresh":
        raise JWTError("Token type verification failed: Expected 'refresh'")
    
    exp_time_decoded = datetime.fromtimestamp(decoded_refresh_payload.get("exp"), tz=UTC) 
    
    print(f"Type: {decoded_refresh_payload.get('type')}")
    print(f"Subject: {decoded_refresh_payload.get('sub')}")
    print(f"Refresh Token Expires: {exp_time_decoded}")
    
except JWTError as e:
    print(f"Refresh Token Verification Failed: {e}")
