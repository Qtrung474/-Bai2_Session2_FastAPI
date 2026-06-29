# 1.Endpoint hiện tại đang được khai báo là /student.
# 2.Lỗi 404 xảy ra vì FastAPI không tìm thấy đường dẫn /students trong router. Trong code chỉ mới đăng ký /student.
# 3.Theo quy chuẩn RESTful API, tài nguyên danh sách cần dùng danh từ số nhiều. /student (số ít) thường dùng cho 1 sinh viên.
# 4.Cú pháp students[0] chỉ trả về phần tử đầu tiên. Yêu cầu là trả về toàn bộ danh sách.
# 5.Đường dẫn chuẩn xác là /students.
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_all_students():
    return students
