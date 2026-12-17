"""Operate a simulated campus assistant. Edit these functions as you go."""
from simulation import run


def choose_worker(free):
    return 0


def should_retry(status, attempt):
    return False


def publish(request_id, posted):
    posted.append(request_id)


def within_target(rows, expected):
    return True


def ready(on_time, status, posted):
    return on_time


if __name__ == "__main__":
    run(choose_worker, should_retry, publish, within_target, ready)
