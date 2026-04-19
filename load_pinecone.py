from database.db import get_db
from backend.car_service import load_data_to_pinecone

# Get DB session
db = next(get_db())

# Load data into Pinecone
load_data_to_pinecone(db)