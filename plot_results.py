import matplotlib.pyplot as plt
import numpy as np

# ====== Dữ liệu tổng hợp theo SNR (bạn có thể chỉnh lại nếu cần) ======
snr = [0, 5, 10, 15, 25]
ber = [0.079, 0.0058, 1e-6, 1e-9, 1e-12]
semantic_acc = [0.0, 0.0, 1.0, 1.0, 1.0]

# ====== 1. Vẽ SNR – BER ======
plt.figure()
plt.plot(snr, ber, marker='o')
plt.xlabel("SNR (dB)")
plt.ylabel("BER")
plt.title("SNR vs BER")
plt.yscale("log")      # thang log để thấy rõ BER nhỏ
plt.grid(True)
plt.savefig("snr_ber.png")
plt.show()

# ====== 2. Vẽ SNR – Semantic Accuracy ======
plt.figure()
plt.plot(snr, semantic_acc, marker='o')
plt.xlabel("SNR (dB)")
plt.ylabel("Semantic Accuracy")
plt.title("SNR vs Semantic Accuracy")
plt.ylim(0, 1.05)
plt.grid(True)
plt.savefig("snr_semantic_accuracy.png")
plt.show()

# ====== 3. So sánh băng thông (ví dụ 10 ảnh của bạn) ======
names = [
    "img1","img2","img3","img4","img5",
    "img6","img7","img8","img9","img10"
]

# KB ảnh gốc (từ log bạn gửi)
img_size_kb = [78.1,82.9,90.2,80.2,70.4,64.0,72.0,80.2,76.1,68.5]

# semantic bytes → đổi sang KB
semantic_bytes = [1465,645,327,2284,1311,1789,1470,2284,1795,2779]
semantic_size_kb = [b/1024 for b in semantic_bytes]

x = np.arange(len(names))
w = 0.35

plt.figure(figsize=(10,5))
plt.bar(x - w/2, img_size_kb, width=w, label="Image (KB)")
plt.bar(x + w/2, semantic_size_kb, width=w, label="Semantic (KB)")
plt.xticks(x, names, rotation=45)
plt.ylabel("Size (KB)")
plt.title("Bandwidth Comparison: Image vs Semantic")
plt.legend()
plt.grid(axis='y')
plt.tight_layout()
plt.savefig("bandwidth_comparison.png")
plt.show()
