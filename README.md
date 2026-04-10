# Semantic UAV Communication

Mô phỏng hệ thống truyền thông ngữ nghĩa cho ảnh UAV bằng pipeline:

1. `Semantic Encoder`: dùng YOLOv8 để trích xuất đối tượng từ ảnh và lưu thành JSON ngữ nghĩa.
2. `Channel`: chuyển JSON thành chuỗi bit, truyền qua kênh `BPSK + AWGN`.
3. `Semantic Decoder + Evaluation`: khôi phục dữ liệu sau kênh, đo `BER`, `Semantic Accuracy` và trực quan hóa kết quả.

Dự án phù hợp cho bài tập lớn hoặc nghiên cứu nhập môn về semantic communication, computer vision và đánh giá ảnh hưởng của nhiễu kênh truyền lên thông tin ngữ nghĩa.

## Mục tiêu

- Giảm lượng dữ liệu cần truyền bằng cách gửi thông tin semantic thay vì gửi toàn bộ ảnh.
- So sánh kích thước ảnh gốc với kích thước semantic JSON.
- Khảo sát ảnh hưởng của `SNR` lên `BER` và độ chính xác ngữ nghĩa.
- Tạo ảnh trực quan object detection sau quá trình truyền qua kênh.

## Pipeline tổng quan

```text
Ảnh UAV
  -> YOLOv8 phát hiện đối tượng
  -> Semantic JSON
  -> JSON to bits
  -> BPSK + AWGN channel
  -> Bits to JSON
  -> Semantic decode
  -> BER / Semantic Accuracy / Ảnh output
```

## Cấu trúc thư mục

```text
semantic_uav/
├── channel/
│   ├── bpsk_awgn.py
│   ├── bits_to_json.py
│   └── json_to_bits.py
├── data/
│   └── images/
├── decoder/
│   └── semantic_decoder.py
├── encoder/
│   ├── output/
│   ├── semantic_encoder.py
│   └── test_yolo.py
├── evaluation/
│   └── semantic_metrics.py
├── test_stage3.py
├── test_channel.py
├── plot_results.py
├── main.py
└── yolov8n.pt
```

## Dữ liệu và đầu ra hiện có

- `data/images/`: 10 ảnh UAV mẫu.
- `encoder/output/`: 10 file JSON semantic đã được sinh sẵn.
- `test_stage3/output_images/`: ảnh detection đầu ra ở một số mức `SNR`.
- `snr_ber.png`, `snr_semantic_accuracy.png`, `bandwidth_comparison.png`: đồ thị minh họa kết quả.

Ví dụ một object trong semantic JSON:

```json
{
  "class_id": 0,
  "class_name": "person",
  "confidence": 0.833,
  "bbox": [744.8, 420.0, 807.4, 540.0]
}
```

## Yêu cầu môi trường

- Python `3.9+`
- Windows, Linux hoặc macOS đều có thể chạy nếu cài đúng thư viện
- File trọng số `yolov8n.pt` đã có sẵn trong repo

Thư viện Python cần dùng:

```bash
pip install ultralytics opencv-python numpy matplotlib
```

Nếu môi trường của bạn chưa có `PyTorch`, hãy cài thêm phiên bản phù hợp với CPU/CUDA theo hướng dẫn chính thức của PyTorch.

## Cách chạy

### 1. Kiểm tra YOLO

```bash
python encoder/test_yolo.py
```

Mục đích: xác nhận thư viện `ultralytics` và model `yolov8n.pt` được load thành công.

### 2. Semantic encoding từ ảnh UAV

```bash
python encoder/semantic_encoder.py
```

Đầu vào:

- Ảnh trong `data/images/`

Đầu ra:

- File JSON semantic trong `encoder/output/`
- Log so sánh dung lượng ảnh gốc và dữ liệu semantic

### 3. Mô phỏng kênh truyền BPSK + AWGN

```bash
python test_channel.py
```

Script này:

- đọc toàn bộ JSON trong `encoder/output/`
- chuyển JSON sang bitstream
- truyền qua kênh `BPSK + AWGN`
- khôi phục lại chuỗi JSON sau kênh
- in `BER`, số bit lỗi và một phần nội dung JSON khôi phục

Bạn có thể đổi mức nhiễu tại biến `SNR_DB` trong `test_channel.py`.

### 4. Đánh giá end-to-end theo nhiều mức SNR

```bash
python test_stage3.py
```

Script này:

- chạy thử với danh sách `SNR_LIST = [0, 5, 10, 15, 25]`
- tính `BER`, `Semantic Accuracy`, `Semantic Error Rate`
- tạo ảnh detection trong `test_stage3/output_images/`

### 5. Vẽ đồ thị kết quả

```bash
python plot_results.py
```

Script sẽ sinh các biểu đồ:

- `snr_ber.png`
- `snr_semantic_accuracy.png`
- `bandwidth_comparison.png`

Lưu ý: dữ liệu trong `plot_results.py` hiện đang được khai báo thủ công để minh họa, bạn có thể chỉnh lại theo log thực nghiệm mới.

## Ý nghĩa các module chính

- `encoder/semantic_encoder.py`: trích xuất object semantic từ ảnh bằng YOLOv8.
- `channel/json_to_bits.py`: chuyển semantic JSON thành bitstream.
- `channel/bpsk_awgn.py`: mô phỏng bit error trên kênh AWGN với điều chế BPSK.
- `channel/bits_to_json.py`: khôi phục chuỗi JSON từ bitstream.
- `decoder/semantic_decoder.py`: giải mã an toàn, tránh crash khi JSON bị lỗi.
- `evaluation/semantic_metrics.py`: tính `Semantic Accuracy` và `Semantic Error Rate`.
- `test_channel.py`: test riêng phần kênh truyền.
- `test_stage3.py`: test toàn pipeline với nhiều mức nhiễu.
- `main.py`: script nhỏ để kiểm tra việc đọc ảnh bằng OpenCV.

## Kết quả mong đợi

Khi `SNR` tăng:

- `BER` giảm mạnh
- khả năng khôi phục JSON tốt hơn
- `Semantic Accuracy` tăng lên
- ảnh output sau decode ổn định hơn

Đồng thời, kích thước semantic JSON thường nhỏ hơn đáng kể so với ảnh gốc, giúp tiết kiệm băng thông truyền.

## Hướng phát triển

- Tự động lưu log thực nghiệm ra CSV/JSON thay vì ghi tay
- Bổ sung mã sửa lỗi kênh (`channel coding`)
- Dùng metric semantic tốt hơn ngoài so khớp `class_id`
- Thử các mô hình detection khác ngoài YOLOv8n
- Đóng gói thành notebook hoặc giao diện demo

## Tác giả

README này được viết để mô tả cấu trúc và cách sử dụng dự án hiện có trong repo. Nếu bạn muốn, tôi có thể viết tiếp phiên bản README theo kiểu:

- ngắn gọn để nộp môn học
- học thuật hơn cho báo cáo
- chuyên nghiệp hơn theo chuẩn GitHub
