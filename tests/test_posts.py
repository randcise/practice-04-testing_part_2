from fastapi.testclient import TestClient

from app.main import app

from app.database import SessionLocal
from app.database import Base
from app.database import engine

from app.models import Post

client = TestClient(app)

Base.metadata.create_all(bind=engine)


def clear_database():

    db = SessionLocal()

    db.query(Post).delete()

    db.commit()

    db.close()


def create_sample_post():

    return client.post(
        "/posts",
        json={
            "title": "Test Post",
            "content": "Content",
            "tags": ["python", "fastapi"],
            "status": "draft",
            "owner_id": 1
        }
    )


def test_create_post():

    clear_database()

    response = create_sample_post()

    assert response.status_code == 200


def test_get_posts():

    clear_database()

    create_sample_post()

    response = client.get("/posts")

    assert response.status_code == 200

    assert len(response.json()) == 1


def test_filter_by_tag():

    clear_database()

    create_sample_post()

    response = client.get("/posts?tag=python")

    assert response.status_code == 200

    assert len(response.json()) == 1


def test_filter_by_status():

    clear_database()

    create_sample_post()

    response = client.get("/posts?status=draft")

    assert response.status_code == 200


def test_get_single_post():

    clear_database()

    create_sample_post()

    response = client.get("/posts/1")

    assert response.status_code == 200


def test_get_non_existing_post():

    clear_database()

    response = client.get("/posts/999")

    assert response.status_code == 404


def test_update_post_by_owner():

    clear_database()

    create_sample_post()

    response = client.put(
        "/posts/1",
        json={
            "title": "Updated",
            "content": "Updated content",
            "tags": ["updated"],
            "status": "draft",
            "owner_id": 1
        }
    )

    assert response.status_code == 200


def test_update_post_forbidden():

    clear_database()

    create_sample_post()

    response = client.put(
        "/posts/1",
        json={
            "title": "Hack",
            "content": "Hack",
            "tags": ["hack"],
            "status": "draft",
            "owner_id": 999
        }
    )

    assert response.status_code == 403


def test_delete_post_by_owner():

    clear_database()

    create_sample_post()

    response = client.delete("/posts/1?user_id=1")

    assert response.status_code == 200


def test_delete_post_by_admin():

    clear_database()

    create_sample_post()

    response = client.delete("/posts/1?user_id=999&is_admin=true")

    assert response.status_code == 200


def test_delete_post_forbidden():

    clear_database()

    create_sample_post()

    response = client.delete("/posts/1?user_id=999")

    assert response.status_code == 403


def test_publish_post():

    clear_database()

    create_sample_post()

    response = client.post("/posts/1/publish")

    assert response.status_code == 200

    assert response.json()["status"] == "published"


def test_publish_non_existing_post():

    clear_database()

    response = client.post("/posts/999/publish")

    assert response.status_code == 404


def test_invalid_create_post():

    clear_database()

    response = client.post("/posts", json={})

    assert response.status_code == 422


def test_multiple_posts():

    clear_database()

    for i in range(5):

        create_sample_post()

    response = client.get("/posts")

    assert len(response.json()) == 5
