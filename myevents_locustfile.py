from locust import HttpUser, task, constant

class MyEventsUser(HttpUser):
    wait_time = constant(0.5)  # Reduced wait time

    @task
    def view_my_events(self):
        self.client.get(
            "/my-events",
            params={"user": "locust_user"},  # REQUIRED by backend
            headers={
                "Connection": "keep-alive"
            }
        )

        