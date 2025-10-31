memory_blocks = [3, 8, 7, 10]

def first_fit(blocks, process_size):
    for i in range(len(blocks)):
        if blocks[i] >= process_size:
            print(f"➡️ First Fit: Cấp phát cho vùng nhớ thứ {i + 1} ({blocks[i]} MB)")
            blocks[i] -= process_size
            return
    print("❌ First Fit: Không đủ bộ nhớ để cấp phát!")

def best_fit(blocks, process_size):
    best_index = -1
    best_size = float('inf')
    for i in range(len(blocks)):
        if blocks[i] >= process_size and blocks[i] < best_size:
            best_size = blocks[i]
            best_index = i
    if best_index != -1:
        print(f"➡️ Best Fit: Cấp phát cho vùng nhớ thứ {best_index + 1} ({blocks[best_index]} MB)")
        blocks[best_index] -= process_size
    else:
        print("❌ Best Fit: Không đủ bộ nhớ để cấp phát!")

def worst_fit(blocks, process_size):
    worst_index = -1
    worst_size = -1
    for i in range(len(blocks)):
        if blocks[i] >= process_size and blocks[i] > worst_size:
            worst_size = blocks[i]
            worst_index = i
    if worst_index != -1:
        print(f"➡️ Worst Fit: Cấp phát cho vùng nhớ thứ {worst_index + 1} ({blocks[worst_index]} MB)")
        blocks[worst_index] -= process_size
    else:
        print("❌ Worst Fit: Không đủ bộ nhớ để cấp phát!")

process_size = int(input("Nhập kích thước tiến trình cần cấp phát (MB): "))

first_blocks = memory_blocks.copy()
best_blocks = memory_blocks.copy()
worst_blocks = memory_blocks.copy()

print("\n===== KẾT QUẢ CẤP PHÁT =====")
first_fit(first_blocks, process_size)
print("Vùng nhớ còn lại:", first_blocks)

best_fit(best_blocks, process_size)
print("Vùng nhớ còn lại:", best_blocks)

worst_fit(worst_blocks, process_size)
print("Vùng nhớ còn lại:", worst_blocks)
