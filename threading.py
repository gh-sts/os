import threading
import time

def worker():
    print("Thread started")
    time.sleep(1)
    print("Thread ended")

thread_list = []

for i in range(3):
    t = threading.Thread(target=worker)
    thread_list.append(t)
    t.start()

for t in thread_list:
    t.join()

print("All threads done")
