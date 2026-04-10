def semantic_accuracy(gt_objects, rx_objects):
    """
    Tính độ chính xác ngữ nghĩa (Semantic Accuracy)

    gt_objects : danh sách object ground truth (từ YOLO gốc)
    rx_objects : danh sách object nhận được sau kênh truyền + decode

    Semantic Accuracy = (số object được nhận đúng class) / (tổng số object GT)
    """

    # Nếu ảnh gốc không có object nào → không thể đánh giá semantic
    if len(gt_objects) == 0:
        return 0.0

    correct = 0

    # So sánh từng object GT với object nhận được
    # zip() giả định thứ tự object được giữ nguyên
    for gt, rx in zip(gt_objects, rx_objects):

        # Kiểm tra class_id có khớp hay không
        # rx.get(..., -1) để tránh lỗi nếu rx thiếu key
        if gt["class_id"] == rx.get("class_id", -1):
            correct += 1

    # Tính tỷ lệ object được khôi phục đúng về mặt ngữ nghĩa
    return correct / len(gt_objects)


def semantic_error_rate(gt_objects, rx_objects):
    """
    Tính Semantic Error Rate (SER)

    Semantic Error Rate = 1 − Semantic Accuracy
    """
    return 1.0 - semantic_accuracy(gt_objects, rx_objects)
