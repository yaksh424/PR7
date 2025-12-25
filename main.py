from fastapi import FastAPI
import uvicorn

# Импортируем роутеры
from routes import users, events

app = FastAPI()

# Регистрируем роутеры
app.include_router(users.user_router, prefix="/user")
app.include_router(events.event_router, prefix="/event")

@app.get("/")
async def root():
    return {"message": "Event Planner API is working!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)