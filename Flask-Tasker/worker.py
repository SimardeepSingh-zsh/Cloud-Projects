import os

import redis
from rq import Queue, Worker

listen = ['default']
redis_url = os.getenv('REDIS_URL') or os.getenv('REDISTOGO_URL', 'redis://localhost:6379')
conn = redis.from_url(redis_url)

if __name__ == '__main__':
    # rq 2.x removed the Connection context manager; pass the connection explicitly.
    worker = Worker([Queue(name, connection=conn) for name in listen], connection=conn)
    worker.work()
