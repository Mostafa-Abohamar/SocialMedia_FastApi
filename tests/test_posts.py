import pytest
from app import schemas


def test_get_all_posts(authorized_client, test_posts):
    res = authorized_client.get("/posts/")
    print(res.json())

    def validate(post):
        return schemas.PostOut(**post)

    posts_map = map(validate, res.json()["data"])
    posts_list = list(posts_map)
    assert len(res.json().get("data")) == len(test_posts)
    assert {post.post.id for post in posts_list} == {post.id for post in test_posts}
    assert res.status_code == 200


def test_unauthorized_user_get_all_posts(client):
    res = client.get("/posts/")
    assert res.status_code == 401


def test_unauthorized_user_get_one_post(client, test_posts):
    res = client.get(f"/posts/{test_posts[0].id}")
    print(res.status_code)
    assert res.status_code == 401


def test_one_post_not_exist(authorized_client):
    res = authorized_client.get("/posts/999")
    assert res.status_code == 404


def test_get_one_post(authorized_client, test_posts):
    res = authorized_client.get(f"/posts/{test_posts[0].id}")
    post = schemas.PostWithVotes(**res.json())
    assert post.id == test_posts[0].id


@pytest.mark.parametrize(
    "title, content, published",
    [
        ("my title", "this content", True),
        ("favorite pizza", "I love chicken", False),
        ("Great pyramid", "world Wonder", True),
    ],
)
def test_create_post(authorized_client, title, content, published):
    res = authorized_client.post(
        "/posts/",
        json={"title": title, "content": content, "published": published},
    )

    assert res.status_code == 201
    created = res.json()["data"]
    assert created["title"] == title
    assert created["content"] == content
    assert created["published"] == published
