# Hand Control

**Hand Control** là ứng dụng desktop điều khiển chuột, âm lượng, độ sáng màn hình và chụp ảnh bằng cử chỉ bàn tay qua webcam.

Ứng dụng sử dụng:

- **MediaPipe Hand Landmarker** để phát hiện 21 điểm mốc bàn tay.
- **OpenCV** để đọc camera, hiển thị khung hình và vẽ landmark.
- **PyAutoGUI** để di chuyển chuột, nhấp chuột, cuộn trang và chụp màn hình.
- **NumPy** để nội suy, làm mượt chuyển động và tính khoảng cách.
- **PyCAW** hoặc phím volume của hệ điều hành để điều chỉnh âm lượng trên Windows.
- **screen-brightness-control** để điều chỉnh độ sáng trên thiết bị hỗ trợ.

## Mục lục

- [Tính năng](#tính-năng)
- [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
- [Cài đặt](#cài-đặt)
- [Chạy ứng dụng](#chạy-ứng-dụng)
- [Cách chọn chế độ](#cách-chọn-chế-độ)
- [Bảng cử chỉ](#bảng-cử-chi)
- [Cách hoạt động](#cách-hoạt-động)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Cấu hình và ngưỡng](#cấu-hình-và-ngưỡng)
- [Khắc phục sự cố](#khắc-phục-sự-cố)
- [Giới hạn](#giới-hạn)

## Tính năng

- Điều khiển con trỏ chuột bằng đầu ngón trỏ.
- Nhấp chuột trái và chuột phải bằng cử chỉ chụm.
- Cuộn trang bằng ngón giữa hoặc ngón út.
- Điều chỉnh âm lượng bằng khoảng cách giữa ngón cái và ngón trỏ.
- Điều chỉnh độ sáng bằng vị trí thẳng đứng của ngón trỏ.
- Chụp màn hình bằng cử chỉ chữ V.
- Chuyển chế độ bằng phím số hoặc bằng cử chỉ nắm tay.
- Hiển thị chế độ hiện tại, trạng thái cử chỉ, FPS và thanh âm lượng/độ sáng trực tiếp trên khung camera.

## Yêu cầu hệ thống

### Phần cứng

- Webcam có thể truy cập từ Windows hoặc hệ điều hành đang sử dụng.
- Chỉ cần một bàn tay xuất hiện rõ trong khung hình.
- Khuyến nghị có ánh sáng đủ và có độ tương phản với phông nền.

### Phần mềm

- Python 3.9 trở lên.
- Windows được khuyến nghị vì phần điều khiển âm lượng và độ sáng được tối ưu cho Windows.
- Pip để quản lý thư viện.
- Kết nối Internet ở lần chạy đầu tiên nếu chưa có file `hand_landmarker.task`.

## Cài đặt

1. Mở terminal tại thư mục gốc của repository, thư mục chứa cả `hand_control/` và file `.venv/` nếu có:

```powershell
cd "D:\A kì 1 năm 4\DACN"
```

2. Tạo môi trường Python ảo:

```powershell
python -m venv .venv
```

3. Kích hoạt môi trường:

```powershell
.venv\Scripts\Activate.ps1
```

Nếu PowerShell chặn script kích hoạt, có thể mở bằng Command Prompt:

```bat
.venv\Scripts\activate.bat
```

4. Cài thư viện bắt buộc:

```powershell
python -m pip install --upgrade pip
python -m pip install opencv-python mediapipe numpy pyautogui
```

5. Cài tùy chọn cho Windows để điều chỉnh âm lượng trực tiếp:

```powershell
python -m pip install pycaw comtypes
```

6. Cài tùy chọn để điều chỉnh độ sáng:

```powershell
python -m pip install screen-brightness-control
```

### Xử lý trường hợp thư viện tùy chọn không được cài

- Nếu `pycaw` hoặc `comtypes` không hoạt động, ứng dụng sẽ chuyển sang dùng phím `volumeup`/`volumedown`.
- Nếu `screen-brightness-control` không được cài, ứng dụng vẫn mở nhưng chế độ độ sáng không thể áp dụng giá trị ra thiết bị.
- Khả năng thay đổi độ sáng còn phụ thuộc phần cứng, driver màn hình và chính sách của hệ điều hành.

### Model nhận diện bàn tay

Lần đầu chạy, nếu không tìm thấy `hand_landmarker.task` trong thư mục làm việc hiện tại, ứng dụng sẽ tải model từ Google Storage.

Có thể tải hoặc cung cấp model thủ công rồi đặt file tại thư mục gốc nơi đang chạy lệnh:

```text
D:\A kì 1 năm 4\DACN\hand_landmarker.task
```

Model chỉ cần tải một lần. Không cần Internet ở những lần chạy sau nếu file đã tồn tại.

## Chạy ứng dụng

Từ thư mục gốc của repository:

```powershell
python -m hand_control.app
```

Hoặc chạy từ thư mục `hand_control`:

```powershell
cd hand_control
python app.py
```

Khi cửa sổ có tiêu đề **Hand Control** đang hoạt động:

- Nhấn `q` để thoát.
- Nhấn `1` để chuyển sang chế độ chuột.
- Nhấn `2` để chuyển sang chế độ âm lượng.
- Nhấn `3` để chuyển sang chế độ độ sáng.
- Nhấn `4` để chuyển sang chế độ chụp màn hình.

## Cách chọn chế độ

Mặc định, ứng dụng khởi động ở chế độ **MOUSE**.

### Chọn bằng phím số

Nhấn `1`, `2`, `3` hoặc `4` trong cửa sổ camera.

| Phím | Chế độ | Hằng số nội bộ |
|---:|---|---|
| `1` | Chuột | `MOUSE` |
| `2` | Âm lượng | `VOLUME` |
| `3` | Độ sáng | `BRIGHTNESS` |
| `4` | Chụp màn hình | `SCREENSHOT` |

### Chọn bằng cử chỉ

1. Nắm tất cả ngón tay và giữ khoảng **0,8 giây**.
2. Mở bàn tay để ngón trỏ, ngón giữa, ngón áp út hoặc ngón út tạo thành số ngón tương ứng.
3. Giữ tư thế ổn định khoảng **0,6 giây**.
4. Chế độ mới sẽ được kích hoạt.

Khi chọn bằng cử chỉ:

- `1 ngón`: Chuột.
- `2 ngón`: Âm lượng.
- `3 ngón`: Độ sáng.
- `4 ngón`: Chụp màn hình.

Lưu ý: chế độ lựa chọn chỉ đếm ngón trỏ, ngón giữa, ngón áp út và ngón út. Ngón cái không được tính.

Nếu không chọn trong **6 giây**, ứng dụng tự thoát khỏi trạng thái chọn chế độ.

Sau khi đổi chế độ, ứng dụng sẽ chờ **1 giây** trước khi cho phép nắm tay kích hoạt lại menu chọn. Khoảng chờ này giúp tránh kích hoạt nhầm.

## Bảng cử chỉ

### 1. Chế độ chuột

| Cử chỉ | Hành động |
|---|---|
| Chỉ giơ ngón trỏ | Di chuyển con trỏ theo đầu ngón trỏ |
| Chụm ngón cái với ngón giữa | Nhấp chuột trái |
| Chụm ngón trỏ với ngón út | Nhấp chuột phải |
| Chỉ giơ ngón giữa | Cuộn lên |
| Chỉ giơ ngón út | Cuộn xuống |

Con trỏ được nội suy từ vùng thao tác của camera sang toàn màn hình.

- Camera chia vùng hoạt động bằng margin 15% ở 4 cạnh.
- Con trỏ được làm mượt theo công thức dùng `SMOOTH = 4`.
- Khoảng cách nhấp tối thiểu giữa hai thao tác là **0,5 giây**.

Các trạng thái nhấp được lưu để tránh kích hoạt lặp khi tư thế chụm vẫn được giữ.

### 2. Chế độ âm lượng

Giữ ngón giữa, ngón áp út và ngón út ở trạng thái co. Thay đổi khoảng cách tương đối giữa đầu ngón cái và đầu ngón trỏ.

- Khoảng cách nhỏ hơn phạm vi cấu hình tương ứng với âm lượng thấp.
- Khoảng cách lớn hơn phạm vi cấu hình tương ứng với âm lượng cao.
- Giá trị âm lượng được làm mượt và hiển thị trên thanh dọc ở cạnh phải cửa sổ.

Nếu ngón giữa, ngón áp út hoặc ngón út đang giơ, ứng dụng tạm dừng điều chỉnh và hiển thị hướng dẫn:

```text
Volume: chi dung ngon cai + tro
```

### 3. Chế độ độ sáng

Giơ riêng ngón trỏ và di chuyển đầu ngón trỏ theo chiều dọc khung camera.

- Ngón trỏ ở vùng trên khung hình: tăng độ sáng.
- Ngón trỏ ở vùng dưới khung hình: giảm độ sáng.
- Giá trị được làm mượt trước khi gửi sang worker điều chỉnh độ sáng.

Độ sáng được thay đổi trong một luồng nền để tránh làm giảm FPS của vòng lặp camera.

### 4. Chế độ chụp màn hình

Giơ ngón trỏ và ngón giữa thành chữ V. Giữ tư thế khoảng **0,4 giây** để chụp.

- Thời gian chờ giữa hai lần chụp là **2 giây**.
- Tên file dạng `screenshot_YYYYMMDD_HHMMSS.png`.
- File được lưu trong thư mục `screenshots/` ở thư mục gốc repository.
- Ví dụ: `D:\A kì 1 năm 4\DACN\screenshots\screenshot_20261201_112034.png`.
- Cửa sổ camera được tạm di chuyển ra ngoài màn hình trong khi chụp để tránh xuất hiện trong ảnh.

## Cách hoạt động

Luồng xử lý chính trong `app.py`:

1. Khởi tạo camera.
2. Tải hoặc mở model `hand_landmarker.task`.
3. Khởi tạo điều khiển âm lượng và worker độ sáng.
4. Đọc từng frame từ camera.
5. Lật frame theo chiều ngang để tạo trải nghiệm gương.
6. Chuyển frame sang RGB và gửi tới MediaPipe.
7. Nhận tối đa một bàn tay vì detector được cấu hình `num_hands = 1`.
8. Tính trạng thái giơ/gập của năm ngón.
9. Cập nhật bộ chọn chế độ hoặc gọi handler của chế độ đang hoạt động.
10. Vẽ landmark, chế độ, trạng thái, FPS và thanh thông số.
11. Tiếp tục vòng lặp cho đến khi nhấn `q`.

Khi không phát hiện bàn tay, ứng dụng đặt trạng thái thành `No hand` và xóa các trạng thái tạm để giảm kích hoạt nhầm.

## Cấu trúc thư mục

```text
DACN/
├── hand_control/
│   ├── __init__.py
│   ├── app.py                # Vòng lặp chính của ứng dụng
│   ├── camera.py             # Mở camera và khởi tạo MediaPipe detector
│   ├── config.py             # Hằng số, ngưỡng và cấu hình chế độ
│   ├── hand_utils.py         # Tính khoảng cách, trạng thái ngón và vẽ bàn tay
│   ├── media_controls.py     # Điều khiển âm lượng và độ sáng nền
│   ├── mode_selection.py     # Chọn chế độ bằng phím tư thế/nắm tay
│   ├── state.py              # Trạng thái dùng chung và object điều khiển
│   ├── ui.py                 # Vẽ giao diện trạng thái trên camera
│   ├── README.md             # Tài liệu dự án
│   └── modes/
│       ├── __init__.py       # Ánh xạ chế độ tới handler
│       ├── mouse.py          # Di chuyển và thao tác chuột
│       ├── volume.py         # Điều chỉnh âm lượng
│       ├── brightness.py     # Điều chỉnh độ sáng
│       └── screenshot.py     # Chụp và lưu ảnh màn hình
├── hand_landmarker.task      # Model MediaPipe nếu đã tải
└── screenshots/              # Thư mục lưu ảnh chụp
```

## Cấu hình và ngưỡng

Các thông số chính được đặt trong `hand_control/config.py`:

| Thông số | Giá trị | Ý nghĩa |
|---|---:|---|
| `CAM_W` / `CAM_H` | `640` / `480` | Độ phân giải yêu cầu của camera |
| `MARGIN` | `0.15` | Lề vùng thao tác chuột trên khung hình |
| `SMOOTH` | `4` | Hệ số làm mượt vị trí chuột |
| `PINCH_RATIO` | `0.30` | Ngưỡng nhận diện tư thế chụm |
| `CLICK_COOLDOWN` | `0.5` giây | Khoảng cách tối thiểu giữa hai lần nhấp |
| `SCROLL_AMOUNT` | `40` | Lượng cuộn mỗi vòng xử lý |
| `VOL_RANGE` | `(0.2, 1.2)` | Phạm vi khoảng cách ngón cái-ngón trỏ |
| `FIST_HOLD` | `0.8` giây | Thời gian nắm tay để mở menu chọn |
| `SELECT_HOLD` | `0.6` giây | Thời gian giữ số ngón để chọn |
| `SELECT_TIMEOUT` | `6.0` giây | Thời gian tối đa ở menu chọn |
| `V_HOLD` | `0.4` giây | Thời gian giữ chữ V để chụp |
| `SHOT_COOLDOWN` | `2.0` giây | Khoảng cách tối thiểu giữa hai ảnh |

Khi muốn tinh chỉnh độ nhạy, hãy bắt đầu từ các thông số sau:

- Tăng `SMOOTH` để con trỏ bớt rung nhưng phản hồi chậm hơn.
- Giảm `PINCH_RATIO` để chụm khó kích hoạt hơn.
- Tăng `PINCH_RATIO` để nhấp nhạy hơn nhưng có thể tăng nhấp nhầm.
- Giảm `VOL_RANGE[0]` và tăng `VOL_RANGE[1]` để mở rộng phạm vi điều chỉnh âm lượng.
- Tăng `FIST_HOLD`, `SELECT_HOLD` hoặc `V_HOLD` để giảm kích hoạt nhầm.

Sau khi thay đổi `config.py`, khởi động lại ứng dụng để dùng giá trị mới.

## Khắc phục sự cố

### Không mở được camera

- Kiểm tra camera đã được kết nối hoặc bật trong Windows.
- Đóng Zoom, Teams, OBS, ứng dụng camera hoặc phần mềm khác đang chiếm camera.
- Kiểm tra quyền truy cập camera của desktop app trong Windows Privacy settings.
- Nếu máy có nhiều camera, thử thay đổi index camera trong `camera.py` từ `0` sang `1` hoặc `2`.

### Không phát hiện tay

- Tăng ánh sáng nhưng tránh ánh sáng mạnh chiếu thẳng vào camera.
- Giữ tay cách camera khoảng một cánh tay.
- Không che khuất cổ tay và các ngón bằng trang phục hoặc vật thể.
- Đặt tay trong khung hình 640x480.
- Tránh phông nền quá nhiễu.

### Không tải được model

- Kiểm tra kết nối Internet.
- Chạy lại ứng dụng tại thư mục gốc của repository.
- Tải thủ công `hand_landmarker.task` rồi đặt trong thư mục làm việc hiện tại.
- Kiểm tra file không bị mất tên, rỗng hoặc đang tải dở.

### Không điều chỉnh được âm lượng

- Kiểm tra loa/audio endpoint hiện tại của Windows.
- Cài lại `pycaw` và `comtypes`.
- Đóng ứng dụng hoặc thiết bị đang thay quyền điều khiển âm lượng.
- Nếu không dùng được PyCAW, thử fallback phím volume bằng cách để `pycaw` không import được.

### Không điều chỉnh được độ sáng

- Cài `screen-brightness-control`.
- Xác nhận màn hình/laptop hỗ trợ điều khiển phần mềm.
- Với màn hình ngoài, kiểm tra driver hoặc cài đặt độ sáng của monitor.
- Nếu thư viện chưa hỗ trợ thiết bị, chế độ vẫn hiển thị trạng thái nhưng giá trị có thể không đổi.

### Chuột di chuyển quá rung

- Tăng `SMOOTH` trong `config.py`.
- Cố định camera thay vì cầm camera tay.
- Giữ tốc độ di chuyển bàn tay ổn định.
- Giữ ngón trỏ trong vùng 15% đến 85% chiều ngang và chiều dọc.

### Nhấn chuột hoặc chụp ảnh bị kích hoạt lặp

- Tăng `CLICK_COOLDOWN` để giảm nhấp nhầm.
- Tăng `SHOT_COOLDOWN` hoặc `V_HOLD`.
- Giữ tư thế sau khi thực hiện thao tác thay vì chuyển tay liên tục.

## Giới hạn

- Detector được cấu hình nhận một tay duy nhất.
- Chất lượng nhận diện phụ thuộc ánh sáng, góc camera và độ che khuất.
- Quyền điều khiển âm lượng và độ sáng có thể khác nhau giữa các thiết bị Windows.
- Điều khiển chuột chỉ hoạt động trong phạm vi màn hình mà PyAutoGUI đang xác định.
- Ứng dụng chưa hỗ trợ cấu hình camera ID bằng tham số dòng lệnh; camera mặc định là device `0`.
- Ứng dụng không tự cài dependency, model hoặc chuyển đổi sang môi trường virtual.
