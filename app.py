from fastapi import FastAPI
from src.core.db import Base, engine
from src.users.controller import user_router


app = FastAPI(debug=True, title="Inventory API", description="API for managing inventory items", version="1.0.0")

app.include_router(user_router)

Base.metadata.create_all(bind=engine)



@app.get("/health")
async def health_check():
    return {"status": "healthy"}