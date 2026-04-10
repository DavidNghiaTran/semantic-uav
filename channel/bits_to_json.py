def bits_to_json(bitstream):
    """
    Chuyển chuỗi bit (0/1) thành chuỗi JSON (string)

    bitstream : danh sách hoặc mảng bit [0,1,0,1,...]
    return    : chuỗi ký tự (JSON string) sau khi khôi phục
    """

    chars = []  # Danh sách lưu các ký tự sau khi chuyển từ bit

    # Duyệt bitstream theo từng nhóm 8 bit (1 byte)
    for i in range(0, len(bitstream), 8):
        byte = bitstream[i:i+8]

        # Nếu byte không đủ 8 bit thì bỏ qua
        # (thường xảy ra nếu bitstream bị cắt ở cuối)
        if len(byte) < 8:
            continue

        # Chuyển 8 bit nhị phân thành số nguyên (0–255)
        value = int("".join(map(str, byte)), 2)

        # Chuyển giá trị ASCII sang ký tự tương ứng
        chars.append(chr(value))

    # Ghép toàn bộ ký tự thành chuỗi JSON hoàn chỉnh
    return "".join(chars)
