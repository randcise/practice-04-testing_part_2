from app.models import Post


def getRelatedPosts(db, post_id, limit=3):
    target_post = db.query(Post).filter(Post.id == post_id).first()

    if not target_post:
        return []

    target_tags = set(target_post.tags.split(","))

    all_posts = db.query(Post).all()

    related = []

    for post in all_posts:

        if post.id == post_id:
            continue

        current_tags = set(post.tags.split(","))

        if target_tags.intersection(current_tags):
            related.append(post)

    return related[:limit]
