from fastapi import FastAPI

app = FastAPI()


#home route
@app.get("/")
def home():
    return{"message": "Hello World from FastAPI"}

#about route

@app.get("/about")
def about():
    return{"message": "This is About Page"}

#User Route 
@app.get("/users")
def users():
    return{
        "users": {"Mohit", "Rohit", "Amit"}
    }