PAGE_SIZE = 1024

page_table = {
    0: 3,
    1: 7,
    2: 1,
    3: 5
}

def paging_simulation(logical_address):
    page_number = logical_address // PAGE_SIZE
    offset = logical_address % PAGE_SIZE

    print(f"\nĐịa chỉ logic: {logical_address} (byte)")
    print(f"Số hiệu trang: {page_number}")
    print(f"Độ lệch (offset): {offset}")

    if page_number in page_table:
        frame_number = page_table[page_number]
        physical_address = frame_number * PAGE_SIZE + offset
        print(f"➡️ Trang {page_number} nằm ở khung {frame_number}")
        print(f"➡️ Địa chỉ vật lý: {physical_address}")
    else:
        print("❌ Page Fault! Trang không tồn tại trong bảng trang.")

try:
    logical_address = int(input("Nhập địa chỉ logic (byte): "))
    paging_simulation(logical_address)
except ValueError:
    print("⚠️ Vui lòng nhập một số nguyên hợp lệ!")
