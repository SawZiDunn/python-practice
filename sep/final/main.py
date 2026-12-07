from fastapi import FastAPI, Request, Query, Body, Form, Depends
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from models import Blog

app = FastAPI()
templates = Jinja2Templates(directory="./templates")

db = {
    "blogs": [],
}

class Query(BaseModel):
    age: int = None
    hobby: str = None

# @app.get("/{name}", response_class=HTMLResponse)
# def index(request: Request, name, query: Query = Depends()):
#     data = {
#         "name": name,
#         **query.model_dump()
#     }
#     return templates.TemplateResponse("index.html", {"request": request, "data": data})

@app.get("/blogs", response_class=HTMLResponse)
def getAllBlogs(request: Request):
    return templates.TemplateResponse("blogs.html", {"request": request, "blogs": db.get("blogs")})

@app.post("/blogs")
async def create_blog(request: Request, blog:Blog = Form(...)):
    if ("blogs" not in db): # not db["blogs"] will raise invalid key error
        db["blogs"] = list()
    db["blogs"].append(blog.model_dump()) # convert pydantic instance to json format
    
    return templates.TemplateResponse("blogs.html", {"request": request, "blogs": db.get("blogs")})

@app.put("/blogs/{id}", response_class=HTMLResponse)
async def update_blog(request: Request, id: int, blog:Blog = Form(...)):
    blog_to_edit = blog.model_dump()
    blogs = db["blogs"]
    blog_index: int = None
    for i, blog in enumerate(blogs):
        if (blog.id == id):
            blog_index = i

    db["blogs"][blog_index] = {"id": id, **blog_to_edit}
    return templates.TemplateResponse("blogs.html", {"request": request, "blogs": db.get("blogs")})

@app.post("/blogs/{id}", response_class=HTMLResponse)
async def delete_blog(request: Request, id: int):
     
    blogs = db["blogs"]
    blog_index = None
    for i, blog in enumerate(blogs):
        if (blog["id"] == id):
            blog_index = i
    db["blogs"].pop(blog_index)
    

    return templates.TemplateResponse("blogs.html", {"request": request, "blogs": db.get("blogs")})




        
