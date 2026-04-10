import json

def safe_semantic_decode(json_str):
    """
    Giải mã (decode) dữ liệu semantic từ chuỗi JSON nhận được sau kênh truyền.

    Mục tiêu:
    - Tránh chương trình bị crash khi JSON bị lỗi do nhiễu bit
    - Đảm bảo hệ thống semantic communication vẫn hoạt động an toàn
    """
    try:
        # Cố gắng parse chuỗi JSON thành object Python
        data = json.loads(json_str)

        # Kiểm tra dữ liệu có đúng định dạng mong đợi không
        # Ở đây semantic data phải là một danh sách các object
        if isinstance(data, list):
            return data   # Trả về danh sách object nhận được (semantic decode thành công)
        else:
            # JSON hợp lệ nhưng không đúng cấu trúc semantic
            return []

    except:
        # Trường hợp JSON bị hỏng do lỗi bit trên kênh truyền (BER > 0)
        # json.loads sẽ throw exception → ta bắt lỗi tại đây
        return []
