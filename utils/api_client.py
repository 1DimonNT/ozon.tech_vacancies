import time
import requests
import allure


class ApiClient:
    def __init__(self, base_url, timeout=30):
        self.base_url = base_url
        self.session = requests.Session()
        self.timeout = timeout
        self.last_response = None

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        start = time.time()
        with allure.step(f"{method} {endpoint}"):
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            self.last_response = response
            allure.attach(str(response.status_code), "status", allure.attachment_type.TEXT)
            if response.text:
                allure.attach(response.text[:500], "response", allure.attachment_type.TEXT)
            allure.attach(f"{(time.time() - start) * 1000:.0f} ms", "duration", allure.attachment_type.TEXT)
            return response

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)
