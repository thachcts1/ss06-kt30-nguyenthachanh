# # Câu 1
# stock = int(input("Nhập số lượng tồn kho của mặt hàng:"))
# if stock >= 50:
#     print("Tình trạng : Hàng đầy kho")
# elif stock >= 10 and stock < 50:
#     print("Tình trạng: Mức an toàn")
# else :
#     print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")


# Câu 2

# defective_items = 0

# while True:
#     order = int(input("Nhập số lượng hàng lỗi của quầy: "))
#     if order == -1:
#         break

#     defective_items += order

# print("Tổng số hàng lỗi thu hồi trong ngày là:", defective_items)


#Câu 3

inventory = 100

while True:
    export_quantity = int(input("Nhập số lượng muốn xuất: "))

    if export_quantity < 0:
        print("Không được nhập số âm, vui lòng nhập lại")
    elif export_quantity > inventory:
        print("Kho không đủ hàng, vui lòng nhập lại")
    else:
        inventory -= export_quantity
        print("Xuất kho thành công")
        print("Tồn kho còn lại:", inventory)
        break
    