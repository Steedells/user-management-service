from fastapi import FastAPI

# Создаем приложение (экземпляр)
app = FastAPI(title="User Management Service")

# Создаем маршрут (ручку/endpoint)
# Когда кто-то зайдет на главную страницу (/), сработает эта функция
@app.get("/")
async def root():
    return {"message": "Hello, World!", "status": "working"}

# Создаем еще один маршрут для проверки
@app.get("/ping")
async def ping():
    return "pong"

@app.get("/users/me")
async def ping():
    return {"okay": "I'm gay", "So sorry": "For that"}
