page_reference = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3]
frames = 3

def fifo_page_replacement(pages, capacity):
    memory = []
    page_faults = 0

    print("=== FIFO Page Replacement ===")
    for page in pages:
        if page not in memory:
            page_faults += 1
            if len(memory) < capacity:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)
        print(f"Truy cập trang {page:2} -> Bộ nhớ: {memory}")
    print(f"Tổng số lỗi trang (FIFO): {page_faults}\n")
    return page_faults


def lru_page_replacement(pages, capacity):
    memory = []
    page_faults = 0
    recent_use = {}

    print("=== LRU Page Replacement ===")
    for time, page in enumerate(pages):
        if page not in memory:
            page_faults += 1
            if len(memory) < capacity:
                memory.append(page)
            else:
                lru_page = min(memory, key=lambda p: recent_use.get(p, -1))
                memory.remove(lru_page)
                memory.append(page)
        recent_use[page] = time
        print(f"Truy cập trang {page:2} -> Bộ nhớ: {memory}")
    print(f"Tổng số lỗi trang (LRU): {page_faults}\n")
    return page_faults


fifo_faults = fifo_page_replacement(page_reference, frames)
lru_faults = lru_page_replacement(page_reference, frames)

print("===== KẾT QUẢ TỔNG KẾT =====")
print(f"Số lỗi trang (FIFO): {fifo_faults}")
print(f"Số lỗi trang (LRU): {lru_faults}")
