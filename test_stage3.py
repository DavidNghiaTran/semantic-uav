import os
import json
import numpy as np
import cv2

# =========================
# Cấu hình
# =========================
JSON_DIR = "encoder/output"
IMAGE_DIR = "data/images"
OUTPUT_DIR = "test_stage3/output_images"

SNR_LIST = [0, 5, 10, 15, 25]

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# Đọc JSON
# =========================
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# =========================
# JSON -> bits
# =========================
def json_to_bits(path):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()

    b = s.encode("utf-8")
    bits = np.unpackbits(np.frombuffer(b, dtype=np.uint8))
    return bits, len(b)

# =========================
# bits -> string
# =========================
def bits_to_string(bits, n_bytes):
    bits = bits[:n_bytes * 8]
    byte_arr = np.packbits(bits).tobytes()

    try:
        return byte_arr.decode("utf-8")
    except:
        return None

# =========================
# AWGN
# =========================
def bpsk_awgn(bits, snr_db):
    bits_f = bits.astype(np.float32)
    x = 2 * bits_f - 1.0

    snr_linear = 10 ** (snr_db / 10)
    noise_var = 1 / (2 * snr_linear)
    noise = np.sqrt(noise_var) * np.random.randn(len(x))

    y = x + noise
    bits_rx = (y > 0).astype(np.uint8)

    bit_err = np.sum(bits_rx != bits)
    ber = bit_err / len(bits)

    return bits_rx, ber, bit_err

# =========================
# Parse JSON
# =========================
def parse_semantic(json_str):
    if json_str is None:
        return []
    try:
        data = json.loads(json_str)

        if isinstance(data, dict) and "detections" in data:
            return data["detections"]

        return data
    except:
        return []

# =========================
# Metrics
# =========================
def semantic_accuracy(gt_objects, rx_objects):
    if len(gt_objects) == 0 or len(rx_objects) == 0:
        return 0.0

    correct = 0
    for gt, rx in zip(gt_objects, rx_objects):
        if gt["class_id"] == rx.get("class_id", -1):
            correct += 1

    return correct / len(gt_objects)

def semantic_error_rate(gt_objects, rx_objects):
    return 1.0 - semantic_accuracy(gt_objects, rx_objects)

# =========================
# TÌM ẢNH TỰ ĐỘNG (FIX LỖI CHÍNH)
# =========================
def find_image(json_name):
    base_prefix = json_name.split("_")[0]  # ví dụ: 0000023

    for img_file in os.listdir(IMAGE_DIR):
        if img_file.startswith(base_prefix):
            return os.path.join(IMAGE_DIR, img_file)

    return None

# =========================
# VẼ DETECTION
# =========================
def draw_detection(image_path, objects, save_path):
    img = cv2.imread(image_path)

    if img is None:
        print(f"❌ Không đọc được ảnh: {image_path}")
        return

    for obj in objects:
        cls = obj.get("class_name", "obj")
        conf = obj.get("confidence", 0.0)
        bbox = obj.get("bbox", [0, 0, 0, 0])

        x, y, w, h = bbox

        pt1 = (int(x), int(y))
        pt2 = (int(x + w), int(y + h))

        cv2.rectangle(img, pt1, pt2, (0, 255, 0), 2)

        cv2.putText(img, f"{cls} {conf:.2f}",
                    (int(x), int(y) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (0,255,0), 2)

    cv2.imwrite(save_path, img)

# =========================
# MAIN
# =========================
for json_name in os.listdir(JSON_DIR):
    if not json_name.endswith(".json"):
        continue

    json_path = os.path.join(JSON_DIR, json_name)

    gt_objects = load_json(json_path)
    bits, n_bytes = json_to_bits(json_path)

    print(f"\n===== Image: {json_name} =====")
    print(f"Objects GT = {len(gt_objects)} | Total bits = {len(bits)}")

    for snr in SNR_LIST:
        bits_rx, ber, bit_err = bpsk_awgn(bits, snr)

        rx_str = bits_to_string(bits_rx, n_bytes)
        rx_objects = parse_semantic(rx_str)

        acc = semantic_accuracy(gt_objects, rx_objects)
        err = semantic_error_rate(gt_objects, rx_objects)

        print(
            f"SNR={snr:2d} dB | "
            f"BER={ber:.2e} | "
            f"bit_err={bit_err:5d} | "
            f"obj_rx={len(rx_objects):2d} | "
            f"SemanticAcc={acc:.2f} | "
            f"SemanticErr={err:.2f}"
        )

        # =========================
        # DETECTION IMAGE
        # =========================
        image_path = find_image(json_name)

        if image_path is None:
            print("❌ Không tìm thấy ảnh cho:", json_name)
            continue

        save_name = f"{json_name.replace('.json','')}_SNR{snr}.jpg"
        save_path = os.path.join(OUTPUT_DIR, save_name)

        if len(rx_objects) > 0:
            draw_detection(image_path, rx_objects, save_path)