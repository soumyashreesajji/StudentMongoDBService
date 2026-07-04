from pymongo import MongoClient
from pymongo.server_api import ServerApi
from app.config import Config

# Create MongoDB Atlas client
client = MongoClient(
    Config.MONGO_URI,
    server_api = ServerApi('1'),
    tls = True,
    retryWrites = True,
    serverSelectionTimeoutMS = 10000,
    connectTimeoutMS = 10000,
    socketTimeoutMS = 10000
)


# Test connection with Mongodb Atlas immediately
try:
    client.admin.command('ping')
    print("MongoDB Atlas connected successfully")
except Exception as e:
    print("MongoDB Atlas connection failed")
    print(e)
    raise

# Database
db = client["student_db"]

# Collection
student_collection = db["student"]

# connection with Database
db = client.student_db

# Collection
student_collection = db.student
