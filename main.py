from fastapi import FastAPI
from src.api.routers import books, users

app = FastAPI()
app.include_router(books.router)
app.include_router(users.router)
@app.get("/")
def root():
    return {"message": "Library API"}
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)