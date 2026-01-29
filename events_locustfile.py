from locust import HttpUser, task, constant

class EventsUser(HttpUser):
    wait_time = constant(0.5)

    @task
    def view_events(self):
        self.client.get(
            "/events",
            params={"user": "locust_user"},  # REQUIRED
            headers={
                "Connection": "keep-alive"
            }
        )