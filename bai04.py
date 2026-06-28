""" 
Phần 1: Phân tích Input/Output

    Input: Danh sách books

    Output: Danh sách sách có quantity <= 5
            nếu không có thì trả về "Không có sách nào sắp hết hàng"

    Điều kiện: quantity <= 5; bỏ qua sách thiếu quantity hoặc quantity < 0

Phần 2: Giải pháp

    Giải pháp 1: Dùng vòng lặp for để duyệt và lọc sách
    Giải pháp 2: Dùng List Comprehension để lọc sách

Phần 3: So sánh lựa chọn

    Tiêu chí	            Vòng lặp for	    List Comprehension
   ----------------------------------------------------------------- 
    Dễ hiểu	                    có                      có
    Ngắn gọn	                ko	                    có
    Xử lý bẫy dữ liệu	        có	                    ko
    Dễ bảo trì	                có	                    có

    -> chọn vòng lặp for để xử lý đk đặc biệt

Phần 4: Các bước xử lý
    Khởi tạo FastAPI.
    Khai báo books.
    Tạo API GET /books/low-stock.
    Duyệt danh sách sách.
    Bỏ qua dữ liệu không hợp lệ.
    Lấy sách có quantity <= 5.
    Trả về kết quả.
    
 """
from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/books/low-stock")
def low_stock_book():
    out_of_stock = []

    for book in books:
        quantity = book.get("quantity")

        if quantity is None:
            continue

        if quantity < 0:
            continue

        if quantity <= 5:
            out_of_stock.append(book)

    if not out_of_stock:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": out_of_stock
    }
