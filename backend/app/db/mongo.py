from typing import List

# In-memory fallback store when MongoDB isn't running locally (e.g., unit tests),
# seamlessly paired with PyMongo when available.
LOGS_STORE: List[dict] = []