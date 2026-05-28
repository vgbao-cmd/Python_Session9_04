order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choise=input("mời bạn nhập lựa chọn (1->4): ").strip()
    if not choise.isdigit():
        print("lựa chọn không hợp lệ")
        continue
    choise=int(choise)
    if choise< 1 or choise>4:
        print("lựa chọn không hợp lệ")
        continue

    if choise==1:
        print("Danh sách đơn hàng hiện tại:")
        if len(order_list)==0:
            print("Danh sách đơn hàng hiện đang trống.")
            continue
        else:
            print("Danh sách đơn hàng hiện tại:")
            stt=1
            for i in order_list:
                print(f"{stt} . {i}")
                stt+=1
    elif choise==2:
        print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
        print("1. Thêm đơn hàng mới")
        print("2. Sửa đơn hàng theo vị trí")
        print("3. Xóa đơn hàng theo vị trí")
        print("4. Quay lại menu chính")
        subject= int(input("Nhập lựa chọn của bạn (1-4): "))
        match subject:
            case 1:
                id_new_order=input("mời nhập mã đơn hàng mới : ").strip().upper()
                status_new_order=input("mời nhập trạng thái đơn hàng mới: ").upper()
                new_order={f"{id_new_order} - {status_new_order}"}
                order_list.append(new_order)
            case 2:
                update_order=int(input("mời nhập vị trí cần sửa : "))
                if 1 <= update_order <= len(order_list):
                    id_update_order=input("mời nhập mã đơn hàng mới :m ").strip().upper()
                    status_update_order=input("mời nhập trạng thái đơn hàng mới : ").upper()

                    updated_order_value = {f"{id_update_order} - {status_update_order}"}
                    index_python = update_order - 1
                    order_list[index_python] = updated_order_value
                else:
                    print("vị trí không hợp lệ")
            case 3:
                delete_order=int(input("mời nhập vị trí cần xoá : "))
                if 1<= delete_order<=len(order_list):
                    current_order=order_list.pop(delete_order)
                else:
                    print("Không tồn tại đơn hàng ở vị trí này")
            case 4:
                print("Đang quay lại menu chính...")
            case _:
                print("Lựa chọn không hợp lệ!")
    elif choise==3:
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0
        for i in order_list:
            part=i.split("-")
            if len(part)>2:
                status=part[1].strip()
                if status=="PENDING":
                    pending_count+=1
                elif status=="DELIVERING":
                    delivering_count+=1
                elif status=="CANCELLED":
                    cancelled_count+=1
                elif status=="COMPLETED":
                    completed_count+=1
        print("===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")            
    elif choise==4:
        print("Thoát chương trình")
        break
    
'''
Input của chương trình gồm lựa chọn chức năng (choice, subject) kiểu int, mã đơn hàng và trạng thái đơn hàng kiểu string, vị trí cần sửa hoặc xóa kiểu int, và danh sách đơn hàng order_list kiểu list.

Output của chương trình là hiển thị menu, danh sách đơn hàng, thông báo thêm/sửa/xóa đơn hàng, thống kê số lượng đơn hàng theo trạng thái và thông báo thoát chương trình.
'''
