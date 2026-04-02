import allure
import jsonschema
from schemas.response_schemas import POST_SCHEMA, USER_SCHEMA


@allure.feature("API Tests")
@allure.story("GET Requests")
class TestGetRequests:

    @allure.title("Получение списка постов")
    def test_get_posts(self, api_client):
        with allure.step("GET /posts"):
            response = api_client.get("/posts")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0

    @allure.title("Получение поста по ID")
    def test_get_post_by_id(self, api_client):
        with allure.step("GET /posts/1"):
            response = api_client.get("/posts/1")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1

    @allure.title("Получение комментариев к посту")
    def test_get_comments(self, api_client):
        with allure.step("GET /posts/1/comments"):
            response = api_client.get("/posts/1/comments")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    @allure.title("Получение пользователя по ID")
    def test_get_user(self, api_client):
        with allure.step("GET /users/1"):
            response = api_client.get("/users/1")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        jsonschema.validate(instance=data, schema=USER_SCHEMA)


@allure.feature("API Tests")
@allure.story("POST Requests")
class TestPostRequests:

    @allure.title("Создание нового поста")
    def test_create_post(self, api_client):
        new_post = {"title": "Test Post", "body": "Test body", "userId": 1}
        with allure.step("POST /posts"):
            response = api_client.post("/posts", json=new_post)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == new_post["title"]
        jsonschema.validate(instance=data, schema=POST_SCHEMA)


@allure.feature("API Tests")
@allure.story("PUT Requests")
class TestPutRequests:

    @allure.title("Обновление поста")
    def test_update_post(self, api_client):
        updated_post = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
        with allure.step("PUT /posts/1"):
            response = api_client.put("/posts/1", json=updated_post)
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == updated_post["title"]


@allure.feature("API Tests")
@allure.story("DELETE Requests")
class TestDeleteRequests:

    @allure.title("Удаление поста")
    def test_delete_post(self, api_client):
        with allure.step("DELETE /posts/1"):
            response = api_client.delete("/posts/1")
        assert response.status_code == 200
