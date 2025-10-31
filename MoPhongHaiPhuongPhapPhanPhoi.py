import random

free_blocks = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

linked_files = {}
indexed_files = {}


def create_linked(filename, n_blocks):
    global free_blocks
    if len(free_blocks) < n_blocks:
        print("❌ Không đủ block trống!")
        return
 
    allocated = random.sample(free_blocks, n_blocks)
    for b in allocated:
        free_blocks.remove(b)

    linked_files[filename] = allocated
    print(f"✅ File '{filename}' (Linked) được cấp phát các block:", " -> ".join(map(str, allocated)))


def create_indexed(filename, n_blocks):
    global free_blocks
    if len(free_blocks) < n_blocks + 1:
        print("❌ Không đủ block trống!")
        return
    index_block = random.choice(free_blocks)
    free_blocks.remove(index_block)
    data_blocks = random.sample(free_blocks, n_blocks)
    for b in data_blocks:
        free_blocks.remove(b)
    indexed_files[filename] = {"index_block": index_block, "data_blocks": data_blocks}
    print(f"✅ File '{filename}' (Indexed) được cấp phát:")
    print(f"  • Block chỉ mục: {index_block}")
    print(f"  • Các block dữ liệu:", data_blocks)


def read_file(filename):
    if filename in linked_files:
        print(f"📖 File '{filename}' (Linked):", " -> ".join(map(str, linked_files[filename])))
    elif filename in indexed_files:
        info = indexed_files[filename]
        print(f"📖 File '{filename}' (Indexed):")
        print(f"  Block chỉ mục: {info['index_block']}")
        print(f"  Dữ liệu:", info["data_blocks"])
    else:
        print("❌ File không tồn tại!")


def delete_file(filename):
    global free_blocks
    if filename in linked_files:
        free_blocks.extend(linked_files[filename])
        del linked_files[filename]
        print(f"🗑️ Đã xóa file '{filename}' (Linked).")
    elif filename in indexed_files:
        info = indexed_files[filename]
        free_blocks.append(info["index_block"])
        free_blocks.extend(info["data_blocks"])
        del indexed_files[filename]
        print(f"🗑️ Đã xóa file '{filename}' (Indexed).")
    else:
        print("❌ File không tồn tại!")
    free_blocks.sort()


def main():
    while True:
        print("\n=== MENU ===")
        print("1. Tạo file (Linked Allocation)")
        print("2. Tạo file (Indexed Allocation)")
        print("3. Đọc file")
        print("4. Xóa file")
        print("5. Xem danh sách block trống")
        print("0. Thoát")
        choice = input("Chọn chức năng: ")

        if choice == "1":
            name = input("Nhập tên file: ")
            n = int(input("Số block cần cấp: "))
            create_linked(name, n)
        elif choice == "2":
            name = input("Nhập tên file: ")
            n = int(input("Số block dữ liệu cần cấp: "))
            create_indexed(name, n)
        elif choice == "3":
            name = input("Nhập tên file: ")
            read_file(name)
        elif choice == "4":
            name = input("Nhập tên file: ")
            delete_file(name)
        elif choice == "5":
            print("📦 Các block trống hiện tại:", free_blocks)
        elif choice == "0":
            print("👋 Thoát chương trình.")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()