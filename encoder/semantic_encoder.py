import os
import json
from ultralytics import YOLO

# ==================================================
# CONFIGURATION
# ==================================================
# Thư mục chứa ảnh đầu vào (ảnh UAV)
IMAGE_DIR = "data/images"

# Thư mục lưu kết quả semantic (file JSON)
OUTPUT_DIR = "encoder/output"

# Mô hình YOLOv8 sử dụng (bản nhẹ - phù hợp demo & nghiên cứu)
MODEL_NAME = "yolov8n.pt"

# Tạo thư mục output nếu chưa tồn tại
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==================================================
# LOAD MODEL
# ==================================================
def load_model():
    """
    Load mô hình YOLOv8 từ thư viện ultralytics
    """
    return YOLO(MODEL_NAME)

# ==================================================
# SEMANTIC ENCODER
# ==================================================
def semantic_encode(model, image_path):
    """
    Thực hiện semantic encoding cho 1 ảnh:
    - Chạy YOLO detection
    - Trích xuất thông tin ngữ nghĩa (semantic objects)

    Output:
    - Danh sách các object được phát hiện
    """
    # Chạy YOLO inference (verbose=False để không in log dài) [0] với mỗi kq của 1 ảnh
    results = model(image_path, verbose=False)[0]

    semantic_objects = []

    # Duyệt qua từng bounding box YOLO phát hiện
    for box in results.boxes:
        cls_id = int(box.cls[0])  # ID của class 0 --> person

        # Lưu thông tin semantic của object
        semantic_objects.append({
            "class_id": cls_id,                       # ID lớp
            "class_name": model.names[cls_id],        # Tên lớp (person, car, ...)
            "confidence": round(float(box.conf[0]), 3),  # Độ tin cậy lấy 3 số thập phân
            "bbox": [round(v, 1) for v in box.xyxy[0].tolist()]  # Bounding box (x1,y1,x2,y2) 
        })

    return semantic_objects

# ==================================================
# SAVE SEMANTIC DATA
# ==================================================
def save_semantic_data(data, output_path):
    """
    Lưu dữ liệu semantic ra file JSON
    """
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)

# ==================================================
# BANDWIDTH METRICS
# ==================================================
def file_size(path):
    """
    Trả về kích thước file (bytes)
    """
    return os.path.getsize(path)

# ==================================================
# MAIN
# ==================================================
def main():
    # Load mô hình YOLO
    model = load_model()

    print("\n--- Semantic Encoding ---")

    # ===== SEMANTIC ENCODING =====
    # Duyệt qua tất cả ảnh trong thư mục IMAGE_DIR
    for img_name in os.listdir(IMAGE_DIR):
        if img_name.lower().endswith((".jpg", ".png")):
            img_path = os.path.join(IMAGE_DIR, img_name)

            # Đổi tên file ảnh sang file JSON tương ứng
            output_path = os.path.join(
                OUTPUT_DIR,
                img_name.replace(".jpg", ".json").replace(".png", ".json")
            )

            # Trích xuất semantic từ ảnh
            semantic_data = semantic_encode(model, img_path)

            # Lưu semantic ra JSON
            save_semantic_data(semantic_data, output_path)

            print(f"[OK] {img_name} → {output_path}")

    print("\n--- Bandwidth Comparison ---")

    # ===== SO SÁNH BĂNG THÔNG =====
    # So sánh dung lượng ảnh gốc và file semantic JSON
    for img_name in os.listdir(IMAGE_DIR):
        if img_name.lower().endswith((".jpg", ".png")):
            img_path = os.path.join(IMAGE_DIR, img_name)
            json_path = os.path.join(
                OUTPUT_DIR,
                img_name.replace(".jpg", ".json").replace(".png", ".json")
            )

            img_size = file_size(img_path)
            json_size = file_size(json_path)

            print(
                f"{img_name}: "
                f"Image = {img_size/1024:.1f} KB | "
                f"Semantic = {json_size} bytes"
            )

# ==================================================
# ENTRY POINT
# ==================================================
if __name__ == "__main__":
    main()
