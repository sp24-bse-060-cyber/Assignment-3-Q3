import os
from locust import HttpUser, task, between

class BookingUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def book(self):
        self.client.post('/' + os.getenv('VARIANT', 'v1') + '/bookings')