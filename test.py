from pymongo import MongoClient

uri = "mongodb+srv://sisuser:Soumya1234@cluster0.n59zh0s.mongodb.net/?appName=Cluster0"

client = MongoClient(uri)
print(client.admin.command("ping"))