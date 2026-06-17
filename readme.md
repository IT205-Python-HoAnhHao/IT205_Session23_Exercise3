# RIKKEI AVIATION MANAGEMENT SYSTEM

## 1. Cấu trúc thư mục dự án

```text
rikkei_aviation/
│
├── main.py
│
├── core/
│   ├── __init__.py
│   ├── logistics.py
│   └── manager.py
│
├── utils/
│   ├── __init__.py
│   ├── time_helper.py
│   └── file_helper.py
│
└── README.md
```

## 2. Vai trò từng Module

### core/logistics.py

* Hiển thị danh sách chuyến bay.
* Tính số thùng nước dự phòng bằng math.ceil().

### core/manager.py

* Tiếp nhận chuyến bay mới.
* Kiểm tra trùng mã chuyến bay.
* Chuẩn hóa mã chuyến bay bằng strip() và upper().

### utils/time_helper.py

* Tính ETA.
* Chuyển đổi chuỗi thời gian thành datetime bằng strptime().
* Cộng thêm số phút bay bằng timedelta().

### utils/file_helper.py

* Tạo thư mục aviation_logs.
* Kiểm tra thư mục tồn tại bằng os.path.exists().

### main.py

* Hiển thị menu.
* Điều hướng chương trình.
* Gọi các hàm từ module khác.

## 3. Tại sao không nên dùng from math import *

Ví dụ:

```python
from math import *
```

Câu lệnh trên sẽ import toàn bộ tên trong module math vào namespace hiện tại.

Tác hại:

### Name Collision

```python
pi = "Rikkei"

from math import *

print(pi)
```

Biến pi của chương trình có thể bị ghi đè bởi math.pi.

### Khó đọc code

```python
result = ceil(10.2)
```

Người đọc không biết ceil đến từ đâu.

Trong khi:

```python
import math

result = math.ceil(10.2)
```

rõ ràng hơn rất nhiều.

### Khó bảo trì

Khi dự án lớn có nhiều module, việc import * dễ gây xung đột tên hàm, biến, class.

Khuyến nghị:

```python
import math
```

hoặc

```python
from math import ceil
```
