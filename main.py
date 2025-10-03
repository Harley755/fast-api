from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Blog(BaseModel) :
    title: str
    body: str
    published: Optional[bool]

@app.get('/')
def index():
    return {'data': 'Bloc list'}


@app.get('/blog/unpublished')
def unpublished():
    return {'data': 'all unpublished blog'}


@app.get('/blog/{id}')
def show(id: int):
    return {'data': id}

@app.get('/blog/{id}/comments')
def comments(id: int):
    return {'data': id}

@app.post('/blog')
def create_blog(blog: Blog):
    return f"{blog.title}"



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)