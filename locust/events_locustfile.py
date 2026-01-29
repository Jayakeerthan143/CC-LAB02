from locust import HttpUser, task, between

class EventsUser(HttpUser):
    # Reduce wait time to increase RPS
    wait_time = between(0.1, 0.3)

    @task
    def view_events(self):
        with self.client.get(
            "/events",
            params={"user": "locust_user"},
            name="/events?user=locust_user",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Status code: {response.status_code}")