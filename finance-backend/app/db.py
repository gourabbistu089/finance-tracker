from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client = AsyncIOMotorClient(settings.MONGO_URI)
db = client.get_default_database()  # uses DB from connection or specify: client['finance_db']
users_collection = db['users']
transactions_collection = db['transactions']
