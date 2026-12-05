import pytest
from app import schemas


def test_get_all_posts(authorized_client, test_posts):
    res = authorized_client.get("/posts/")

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


def test_create_post_default_published_true(authorized_client):
    res = authorized_client.post(
        "/posts/", json={"title": "some title", "content": "some content"}
    )
    created_post = schemas.Post(**res.json().get("data"))
    assert res.status_code == 201
    assert created_post.title == "some title"
    assert created_post.content == "some content"
    assert created_post.published == True


def test_unauthorized_user_create_post(client):
    res = client.post(
        "/posts/", json={"title": "some title", "content": "some content"}
    )
    assert res.status_code == 401


def test_unauthorized_user_delete_post(client, test_posts):
    res = client.delete(f"/posts/{test_posts[0].id}")
    assert res.status_code == 401


def test_delete_post_success(authorized_client, test_posts):
    res = authorized_client.delete(f"/posts/{test_posts[0].id}")
    assert res.status_code == 204


def test_delete_post_non_exist(authorized_client):
    res = authorized_client.delete("/posts/777")
    res.status_code = 404


def test_delete_another_user_post(authorized_client, test_posts):
    res = authorized_client.delete(f"/posts/{test_posts[3].id}")
    assert res.status_code == 403


def test_update_post(authorized_client, test_posts):
    data = {
        "title": "updated title",
        "content": "updated content",
    }
    res = authorized_client.put(f"/posts/{test_posts[0].id}", json=data)
    updated_post = schemas.Post(**res.json())
    assert res.status_code == 200
    assert updated_post.title == data["title"]
    assert updated_post.content == data["content"]


def test_update_another_user_post(authorized_client, test_posts):
    data = {
        "title": "updated title",
        "content": "updated content",
    }
    res = authorized_client.put(f"/posts/{test_posts[3].id}", json=data)
    assert res.status_code == 401


def test_unauthorized_user_update_post(client, test_posts):
    res = client.put(f"/posts/{test_posts[0].id}")
    assert res.status_code == 401


def test_update_post_non_exist(authorized_client):
    res = authorized_client.put("/posts/777")
    res.status_code = 404
