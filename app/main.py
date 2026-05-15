from fastapi import FastAPI, HTTPException

from app.database import SessionLocal, engine, Base
from app.models import Post
from app.schemas import PostCreate
from app.crud import create_post

app = FastAPI()


# створення таблиць при старті
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


# CREATE
@app.post("/posts")
def create_post_endpoint(post: PostCreate):
    db = SessionLocal()

    created = create_post(db, post)

    db.close()
    return created


# READ ALL + FILTER
@app.get("/posts")
def get_posts(tag: str = None, status: str = None):
    db = SessionLocal()

    query = db.query(Post)

    if tag:
        query = query.filter(Post.tags.contains(tag))

    if status:
        query = query.filter(Post.status == status)

    result = query.all()

    db.close()
    return result


# READ ONE
@app.get("/posts/{post_id}")
def get_post(post_id: int):
    db = SessionLocal()

    post = db.query(Post).filter(Post.id == post_id).first()

    db.close()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return post


# UPDATE (ВАЖЛИВО для твоїх тестів → PUT має бути!)
@app.put("/posts/{post_id}")
def update_post(post_id: int, data: PostCreate):
    db = SessionLocal()

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        db.close()
        raise HTTPException(status_code=404, detail="Post not found")

    # перевірка власника
    if post.owner_id != data.owner_id:
        db.close()
        raise HTTPException(status_code=403, detail="Forbidden")

    post.title = data.title
    post.content = data.content
    post.tags = ",".join(data.tags)
    post.status = data.status

    db.commit()
    db.refresh(post)
    db.close()

    return post


# DELETE (ВАЖЛИВО для 405 fix)
@app.delete("/posts/{post_id}")
def delete_post(post_id: int, user_id: int, is_admin: bool = False):
    db = SessionLocal()

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        db.close()
        raise HTTPException(status_code=404, detail="Post not found")

    # доступ тільки власник або адмін
    if post.owner_id != user_id and not is_admin:
        db.close()
        raise HTTPException(status_code=403, detail="Forbidden")

    db.delete(post)
    db.commit()
    db.close()

    return {"message": "deleted"}


# PUBLISH
@app.post("/posts/{post_id}/publish")
def publish_post(post_id: int):
    db = SessionLocal()

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        db.close()
        raise HTTPException(status_code=404, detail="Post not found")

    post.status = "published"

    db.commit()
    db.refresh(post)
    db.close()

    return post