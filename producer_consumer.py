import threading 
import random
import time

BUFFER_SIZE = 5

buffer = [0] * BUFFER_SIZE
in_index = out_index = count = 0

mutex = threading.Lock()
not_full = threading.Condition(mutex)
not_empty = threading.Condition(mutex)

def producer():
    global in_index, out_index, count
    while True:
        item = random.randint(0,99)

        with not_full:
            while count == BUFFER_SIZE:
                not_full.wait()
            buffer[in_index] = item
            print(f'Produced: {item} at {in_index}')
            in_index = (in_index + 1) % BUFFER_SIZE
            count += 1

            not_empty.notify()

            time.sleep(1)

def consumer():
    global in_index, out_index, count
    while True:
        with not_empty:
            while count == 0:
                not_empty.wait()

            item = buffer[out_index]
            print(f'consumes {item} at {out_index}')
            out_index = (out_index + 1) % BUFFER_SIZE
            count -= 1

            not_full.notify
        time.sleep(1)

if __name__ == '__main__':
    prod_thread = threading.Thread(target=producer)
    cons_thread = threading.Thread(target=consumer)

    prod_thread.start()
    cons_thread.start()

    prod_thread.join()
    cons_thread.join()