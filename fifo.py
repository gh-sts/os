from queue import Queue

def PageFaults(pages, n, capacity):
    s = set()         
    indexes = Queue()  
    page_faults = 0

    for i in range(n):
        current_page = pages[i]

        if len(s) < capacity:
            if current_page not in s:
                s.add(current_page)
                indexes.put(current_page)
                page_faults += 1

        else:
            if current_page not in s:
                old = indexes.get()
                s.remove(old)

                s.add(current_page)
                indexes.put(current_page)
                page_faults += 1

    return page_faults


pages = [7, 0, 1, 2, 0, 3, 0, 4]
n = len(pages)
capacity = 3

print("Total Page Faults:", PageFaults(pages, n, capacity))
