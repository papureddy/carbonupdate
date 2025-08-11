import bcrypt
from pymongo import MongoClient

# MongoDB setup
client = MongoClient("mongodb+srv://<username>:<password>@cluster0.mongodb.net/")
db = client["CarbonApp"]
users_col = db["users"]

# Register a new user
def register_user(username, password, email):
    if users_col.find_one({"username": username}):
        return False, "Username already exists"
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    users_col.insert_one({"username": username, "password": hashed_pw, "email": email})
    return True, "Registration successful"

# Authenticate user login
def login_user(username, password):
    user = users_col.find_one({"username": username})
    if not user:
        return False, "User not found"
    if bcrypt.checkpw(password.encode('utf-8'), user["password"]):
        return True, user
    else:
        return False, "Incorrect password"

