import json

def json_to_bits(json_path):
    """
    Chuyển file JSON (semantic data) thành chuỗi bit nhị phân

    json_path : đường dẫn tới file .json
    return    : danh sách bit [0,1,0,1,...]
    """

    # Mở file JSON và đọc dữ liệu semantic
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Chuyển dữ liệu Python (list/dict) thành chuỗi JSON
    json_str = json.dumps(data)

    bitstream = []

    # Duyệt từng ký tự trong chuỗi JSON
    for ch in json_str:
        # Chuyển ký tự sang mã ASCII (ord)
        # Sau đó biểu diễn dưới dạng nhị phân 8 bit
        bits = format(ord(ch), "08b")

        # Tách chuỗi bit và thêm bit (0/1) vào bitstream
        bitstream.extend([int(b) for b in bits])

    return bitstream
