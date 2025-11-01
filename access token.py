from jose import JWTError, jwt
from datetime import datetime, timedelta, UTC # CRITICAL: Added UTC for modern, timezone-aware time handling

# --- JWT CONFIGURATION ---
SECRET_KEY = "123qwerty456asdf789zxcv0"
ALGORITHM = "HS256"

# NOTE: For security, a standalone Access Token should be short. 
# 30 minutes is too long for an exposed token. Set to 5 minutes as a learning baseline.
ACCESS_TOKEN_EXPIRE_MINUTES = 5 

# --- USER INPUT ---

print("--- Access Token Creation Demo ---")

# Use robust input handling
while True:
    username = input("Enter your username: ").strip()
    email = input("Enter your email: ").strip()
    # Password is not used in the token but collected for completeness
    password = input("Enter your password: ").strip() 

    if username and email and password:
        break
    else:
        print("\n❌ Invalid input. All fields are required and cannot be blank. Try again.")

# --- TOKEN GENERATION ---

# 1. Calculate Expiry Time (The Fix)
# CORRECTED: Use datetime.now(UTC) to generate an aware datetime object.
current_time = datetime.now(UTC)
expire_time = current_time + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

# 2. Define Payload (Claims)
payload = {
    "sub": username,      # Subject (usually the User ID or Username)
    "email": email,       # Custom claim
    "exp": expire_time,   # Expiry time (CRITICAL CLAIM)
    "iat": current_time   # Issued At time
}

# 3. Generate Token
# SYNTAX: jwt.encode(payload, secret_key, algorithm)
token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

print("\n--- Results ---")
print(f"✅ Access Token (Expires in {ACCESS_TOKEN_EXPIRE_MINUTES} minutes):")
print(token)
print(f"Expires at: {expire_time}")

# --- TOKEN DECODING DEMO ---

print("\n--- Decoding & Verification Demo ---")
try:
    # Decode the token to verify the claims
    decoded_payload = jwt.decode(
        token, 
        SECRET_KEY, 
        algorithms=[ALGORITHM]
    )
    
    # Extract expiration time and convert the Unix timestamp back to a human-readable, aware datetime
    exp_time_decoded = datetime.fromtimestamp(decoded_payload.get("exp"), tz=UTC) 
    
    print(f"Decoded Subject: {decoded_payload.get('sub')}")
    print(f"Decoded Expiration: {exp_time_decoded}")
    print("Verification Status: Signature is valid and token is not expired.")

except JWTError as e:
    print(f"Verification Failed: {e}")
