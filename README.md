# LibSeat Booking API – Q3

## Project Overview

This project implements two versions of a booking API for the LibSeat university library seat-booking application using Python and FastAPI.

The purpose is to compare synchronous booking with queue-based background processing using Locust performance testing.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Locust
- Python Queue
- Threading

## Project Files

- `app.py` – Contains the two booking API endpoints.
- `locustfile.py` – Contains the Locust load-testing script.

## API Versions

### V1 – Synchronous Booking

- Endpoint: `POST /v1/bookings`
- Simulates a 300ms processing delay.
- Returns booking status as `confirmed`.

### V2 – Queue-Based Booking

- Endpoint: `POST /v2/bookings`
- Adds requests to a background queue.
- Processes requests using a worker thread.
- Immediately returns `received`.

## Installation

Install the required packages:

```bash
pip install fastapi uvicorn locust
```

## Run the Application

Start the FastAPI server:

```bash
python -m uvicorn app:app --reload
```

Open API documentation:

http://127.0.0.1:8000/docs

## Locust Performance Testing

### Test V1

```powershell
$env:VARIANT="v1"
locust -f locustfile.py --host http://127.0.0.1:8000
```

### Test V2

```powershell
$env:VARIANT="v2"
locust -f locustfile.py --host http://127.0.0.1:8000
```

Open Locust:

http://localhost:8089

Run tests with:
- 100 users
- 200 users

Keep spawn rate and test duration consistent.

## Performance Results

Record actual p95 response times from Locust:

| Version | Users | p95 Response Time |
|---|---:|---|
| V1 | 100 | Pending testing |
| V1 | 200 | Pending testing |
| V2 | 100 | Pending testing |
| V2 | 200 | Pending testing |

## Limitations

The queue is stored in memory. Pending requests may be lost if the application server crashes. A production system should use a durable queue or database-backed mechanism.

## Conclusion

This project compares synchronous and queue-based booking APIs to understand their response-time differences under different user loads.
