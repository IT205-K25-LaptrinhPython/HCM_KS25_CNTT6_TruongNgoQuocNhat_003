class CourseRegistration:
    def __init__(self,id,student_name,course_name,tuition_fee,discount,extra_fee):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0
        self.fee_type = ""

    def calculate_total_fee(self):
        self.total_fee = self.tuition_fee - self.discount + self.extra_fee

    def classify_fee(self):
        if self.total_fee >= 15000000:
            self.fee_type = "Rất cao"
        elif self.total_fee >= 7000000:
            self.fee_type = "Cao"
        elif self.total_fee >= 3000000:
            self.fee_type = "Trung bình"
        else:
            self.fee_type = "Thấp"

class CourseRegistrationManager:
    def __init__(self):
        self.registrations :list[CourseRegistration]= []

    def show_all(self):
        if len(self.registrations) == 0:
            print("Danh sách đăng ký khóa học đang rỗng!")
        else: 
            print(f"{'Mã đăng ký':<10} | {'Họ tên học viên':<17} | {'Tên khóa học':<15} | {'Học phí gốc':<14} | {'Giảm giá':<10} | {'Phụ phí':<10} | {'Tổng học phí':<15} | {'Phân loại học phí'}")
            print("===================================================================================================================================")
            for reg in self.registrations:
                print(f"{reg.id:<10} | {reg.student_name:<17} | {reg.course_name:<15} | {reg.tuition_fee:<14} | {reg.discount:<10} | {reg.extra_fee:<10} | {reg.total_fee:<15} | {reg.fee_type}")
            print("===================================================================================================================================")

    def add_registration(self):
        while True:
            registration_id = input("Nhập mã đăng ký: ")
            if not registration_id:
                print("Không được để trống")
                continue
            for reg in self.registrations:
                if registration_id == reg.id:
                    print("Mã đăng ký không được trùng")
                    break
            else:
                break
        while True:
            registration_student_name = input("Nhập họ tên học viên: ")
            if not registration_student_name:
                print("Không được để trống")
                continue
            else:
                break
        while True:
            registration_course_name = input("Nhập tên khóa học: ")
            if not registration_course_name:
                print("Không được để trống")
                continue
            else:
                break
        while True:
            try:
                registration_tuition_fee = float(input("Nhập học phí gốc: "))
                if registration_tuition_fee < 0:
                    print("Số phải lớn hơn không")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True:
            try:
                registration_discount = float(input("Nhập số tiền giảm: "))
                if registration_discount < 0:
                    print("Số phải lớn hơn không")
                    continue
                if registration_discount > registration_tuition_fee:
                    print("Giảm giá không được lớn hơn học phí gốc")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True:
            try:
                registration_extra_fee = float(input("Nhập phụ phí: "))
                if registration_extra_fee < 0:
                    print("Số phải lớn hơn không")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        new_registrations = CourseRegistration(registration_id,registration_student_name,registration_course_name,registration_tuition_fee,registration_discount,registration_extra_fee)
        new_registrations.calculate_total_fee()
        new_registrations.classify_fee()
        self.registrations.append(new_registrations)
        print("Thêm đăng ký khóa học thành công!")

    def update_registration(self):
        update_registration_id = input("Nhập mã đăng ký cần cập nhật: ")
        if not update_registration_id:
            print("Không được để trống")
            return
        for reg in self.registrations:
            if update_registration_id == reg.id:
                while True:
                    try:
                        update_registration_tuition_fee = float(input("Nhập học phí gốc: "))
                        if update_registration_tuition_fee < 0:
                            print("Số phải lớn hơn không")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                while True:
                    try:
                        update_registration_discount = float(input("Nhập số tiền giảm: "))
                        if update_registration_discount < 0:
                            print("Số phải lớn hơn không")
                            continue
                        if update_registration_discount > update_registration_tuition_fee:
                            print("Giảm giá không được lớn hơn học phí gốc")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                while True:
                    try:
                        update_registration_extra_fee = float(input("Nhập phụ phí: "))
                        if update_registration_extra_fee < 0:
                            print("Số phải lớn hơn không")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                reg.tuition_fee = update_registration_tuition_fee
                reg.discount = update_registration_discount
                reg.extra_fee = update_registration_extra_fee
                reg.calculate_total_fee()
                reg.classify_fee()
                print("Cập nhật học phí thành công!")
                break
        else:
            print("Không tìm thấy đăng ký khóa học cần cập nhật!")
    
    def delete_registration(self):
        delete_registration_id = input("Nhập mã đăng ký cần xóa: ")
        if not delete_registration_id:
            print("Không được để trống")
            return
        for reg in self.registrations:
            if delete_registration_id == reg.id:
                choice_delete = input("Bạn có chắc muốn xóa đăng ký khóa học này không?(Y/N): ").lower()
                match choice_delete:
                    case "y":
                        self.registrations.remove(reg)
                        print("Xóa đăng ký khóa học thành công!")
                        break
                    case "n":
                        print("Đã hủy thao tác xóa")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")
                        break
        else:
            print("Không tìm thấy đăng ký khóa học cần xóa!")

    def search_registration(self):
        search_key = input("Nhập từ khóa tìm kiếm: ")
        found = False
        for reg in self.registrations:
            if search_key.lower() in reg.student_name.lower() or search_key.lower() in reg.course_name.lower():
                print(f"{reg.student_name} - {reg.course_name}")
                found = True
        if found == False:
            print("Không tìm thấy đăng ký khóa học phù hợp!")

def menu():
    print("""
====================MENU=====================
1. Hiển thị danh sách đăng ký khóa học
2. Thêm đăng ký khóa học mới
3. Cập nhật học phí
4. Xóa đăng ký khóa học
5. Tìm kiếm đăng ký
6. Thoát
=============================================""")
    
def main():
    current_manager = CourseRegistrationManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                current_manager.show_all()
            case "2":
                current_manager.add_registration()
            case "3":
                current_manager.update_registration()
            case "4":
                current_manager.delete_registration()
            case "5":
                current_manager.search_registration()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý khóa học!")
                break
            case _:
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()