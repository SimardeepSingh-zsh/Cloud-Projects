import os
import time

from flask import Flask, request
from rq import Queue

from worker import conn

app = Flask(__name__)
q = Queue(connection=conn)


def background_task(n):
    """Function that returns len(n) and simulates a delay."""
    delay = 2
    print("Task running")
    print(f"Simulating a {delay} second delay")
    time.sleep(delay)
    print(len(n))
    print("Task complete")
    return len(n)


@app.route("/task", methods=['POST'])
def add_task():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or 'n' not in data:
        return "No n", 400
    job = q.enqueue(background_task, data['n'])
    return f"Task ({job.id}) added to queue at {job.enqueued_at}"


if __name__ == "__main__":
    # Debug stays off; the Werkzeug debugger allows code execution.
    app.run(host=os.getenv("HOST", "0.0.0.0"), port=int(os.getenv("PORT", "5000")))
