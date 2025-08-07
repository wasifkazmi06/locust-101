from locust import HttpUser, task

class HelloWorldUser(HttpUser):
    @task
    def pay_later(self):
        self.client.get("/pay-later")

    @task
    def offers(self):
        self.client.get("/offers")