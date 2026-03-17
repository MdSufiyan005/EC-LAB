import multiprocessing
import time


def cpu_load(duration):
    """Run CPU load for a limited time (safe)."""
    end_time = time.time() + duration
    while time.time() < end_time:
        _ = 12345 * 67890  # dummy computation


if __name__ == "__main__":
    cores = multiprocessing.cpu_count()
    print(f"Running controlled load on {cores} cores...")

    processes = []

    for _ in range(cores):
        p = multiprocessing.Process(target=cpu_load, args=(10,))  # run for 10 sec
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    print("Load test completed safely.")