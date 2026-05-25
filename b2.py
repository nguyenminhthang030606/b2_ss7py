#transaction.strip() không thay đổi vì không gán lại giá trị cho biến
# chuỗi gd thực tế phân tách bằng dấu | 
# transaction.split("-") sai vì trong bài có dấu - ở python-01 nếu split nó sẽ tách thành 2 chuỗi mà bài yêu cầu in ra 4 chuỗi nên cần phải tìm  tách các dấu | để lấy đúng các phần cần thiết
# khi tách bằng sai delimiter sẽ dẫn đến lỗi khi truy cập phần tử trong mảng parts vì số phần tử sẽ không đúng với mong đợi
#cần strip để loại bỏ khoảng trắng sau khi tách chuỗi
# amount = "15000000" đây là một chuỗi nếu muốn sử dụng các toán tử thì cần phải chuyển dữ liệu sang kiểu số nguyên hoặc số thực

transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "
transaction = transaction.strip()
parts = transaction.split(" | ")
student_name = parts[0].title()
course_code = parts[1]
amount = int(parts[2])
status = parts[3].upper()
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)