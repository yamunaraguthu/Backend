from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return {"amma":"nanna"}

@app.get("/about")
def yamuna():
    return {"message":"about"}

@app.get("/user/{id}")
def user(id):
    return {"user_id":id}

@app.get("/search")
def search(name):
    return {"name":name}

@app.get("/add")
def add(a:int,b:int):
    return {"sum":a+b}

@app.post("/create")
def create(name):
    return {"created":name}

