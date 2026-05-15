from app.related import getRelatedPosts

from app.database import SessionLocal
from app.database import engine
from app.database import Base

from app.models import Post

Base.metadata.create_all(bind=engine)


def clear_database():

    db = SessionLocal()

    db.query(Post).delete()

    db.commit()

    db.close()


def test_related_posts():

    clear_database()

    db = SessionLocal()

    post1 = Post(
        title="Python",
        content="Python Content",
        tags="python,backend",
        status="draft",
        owner_id=1
    )

    post2 = Post(
        title="FastAPI",
        content="FastAPI Content",
        tags="python,api",
        status="draft",
        owner_id=1
    )

    post3 = Post(
        title="Java",
        content="Java Content",
        tags="java",
        status="draft",
        owner_id=1
    )

    db.add(post1)
    db.add(post2)
    db.add(post3)

    db.commit()

    related = getRelatedPosts(db, 1)

    db.close()

    assert len(related) == 1
