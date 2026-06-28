from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/Students")
def get_students():
    return students

'''Client
   │
   │ GET /getStudents
   ▼
Uvicorn (ASGI Server)
   │
   ▼
FastAPI
   │
   │ Tìm route "/getStudents"
   ▼
@app.get("/getStudents")
   │
   ▼
get_students()
   │
   ▼
return "Danh sach hoc sinh vien: " + str(students)
   │
   ▼
FastAPI tạo HTTP Response
   │
   ▼
Client nhận dữ liệu'''

# 2. vì sao FastAPI không nên trả về string trong API JSON, là vì thứ nhất forntend ko thể duyệt dc danh sách ,
# ko thể truy cập vào danh sách
# khó mở rộng

# 3. lỗi trong thiết kế REST endpoint (naming convention), /getStudents ko dc đặt tên endpoint chứa các hàng động