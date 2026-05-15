from sqlalchemy.orm import Session

from app.models import Post


def create_post(db: Session, data):
    post = Post(
        title=data.title,
        content=data.content,
        tags=",".join(data.tags),
        status=data.status,
        owner_id=data.owner_id
    )

    db.add(post)

    db.commit()

    db.refresh(post)

    return post
