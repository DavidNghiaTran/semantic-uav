import os
from channel.json_to_bits import json_to_bits
from channel.bpsk_awgn import bpsk_awgn
from channel.bits_to_json import bits_to_json

# ==================================================
# CONFIGURATION
# ==================================================

# Thư mục chứa các file semantic JSON (đầu ra của semantic encoder – YOLO)
JSON_DIR = "encoder/output"

# Mức SNR dùng để test kênh truyền
# Có thể đổi thành 0, 5, 10, 15, 25 để khảo sát nhiều mức nhiễu
SNR_DB = 10

# ==================================================
# MAIN TEST LOOP
# ==================================================

# Duyệt toàn bộ file trong thư mục JSON_DIR
for file_name in os.listdir(JSON_DIR):

    # Chỉ xử lý các file .json
    if not file_name.endswith(".json"):
        continue

    # Đường dẫn đầy đủ tới file JSON
    json_path = os.path.join(JSON_DIR, file_name)

    print(f"\n===== File: {file_name} =====")

    # --------------------------------------------------
    # 1. Chuyển semantic JSON → chuỗi bit nhị phân
    # --------------------------------------------------
    bits = json_to_bits(json_path)
    print("Total bits:", len(bits))

    # --------------------------------------------------
    # 2. Truyền bit qua kênh BPSK + AWGN
    # --------------------------------------------------
    noisy_bits, ber, err = bpsk_awgn(bits, snr_db=SNR_DB)

    print("SNR =", SNR_DB, "dB")
    print("BER =", ber)
    print("Bit errors =", err)

    # --------------------------------------------------
    # 3. Khôi phục lại JSON từ chuỗi bit sau kênh
    # --------------------------------------------------
    json_noisy = bits_to_json(noisy_bits)

    # --------------------------------------------------
    # 4. In thử 300 ký tự đầu để kiểm tra mức độ “đọc được”
    # --------------------------------------------------
    print("Recovered JSON (first 300 chars):")
    print(json_noisy[:300])
