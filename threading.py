import threading
import time

def wokrer():
    print(f"Thead started")
    time.sleep(1)
    print(f"Thread Ended")

threads[]

for i in range(3):
    t = threading.Thread(target=worker)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("all Threads done")