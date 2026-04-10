import math
import random

def Q(x):
    """
    Hàm Q-function trong lý thuyết thông tin

    Q(x) = xác suất một biến ngẫu nhiên Gaussian chuẩn
           vượt quá giá trị x

    Dùng để tính BER lý thuyết cho kênh AWGN
    """
    return 0.5 * math.erfc(x / math.sqrt(2))


def bpsk_awgn(bitstream, snr_db):
    """
    Mô phỏng truyền bitstream qua kênh AWGN với điều chế BPSK

    bitstream : danh sách bit [0,1,0,1,...]
    snr_db    : SNR tính theo dB
    return    :
        - noisy_bits : chuỗi bit sau khi qua kênh nhiễu
        - ber        : BER lý thuyết của BPSK tại SNR cho trước
        - error_count: số bit bị lỗi thực tế
    """

    # Chuyển SNR từ dB sang dạng tuyến tính
    snr_linear = 10 ** (snr_db / 10)

    # BER lý thuyết của BPSK trên kênh AWGN
    # BER = Q(sqrt(2 * SNR))
    ber = Q(math.sqrt(2 * snr_linear))

    noisy_bits = []   # Chuỗi bit sau khi truyền
    error_count = 0   # Đếm số bit bị lật (bit error)

    # Duyệt từng bit trong chuỗi đầu vào
    for bit in bitstream:

        # Sinh số ngẫu nhiên để mô phỏng xác suất lỗi
        if random.random() < ber:
            # Xảy ra lỗi: bit bị lật (0 → 1 hoặc 1 → 0)
            noisy_bits.append(1 - bit)
            error_count += 1
        else:
            # Không lỗi: bit được giữ nguyên
            noisy_bits.append(bit)

    return noisy_bits, ber, error_count
