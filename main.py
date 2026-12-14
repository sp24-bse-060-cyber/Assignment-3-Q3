from fastapi import FastAPI
from queue import Queue
from threading import Thread
from time import sleep

app = FastAPI()
jobs = Queue()

def confirm():
    sleep(0.3)

def worker():
    while True:
        jobs.get()
        try:
            confirm()
        finally:
            jobs.task_done()

Thread(target=worker, daemon=True).start()

@app.post('/v1/bookings')
def booking_v1():
    confirm()
    return {'status': 'confirmed'}

@app.post('/v2/bookings')
def booking_v2():
    jobs.put(1)
    return {'status': 'received'}