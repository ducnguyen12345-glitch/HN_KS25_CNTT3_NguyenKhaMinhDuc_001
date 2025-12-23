def calculate_weighted_average(values, weights):
    """
    Tính điểm trung bình có trọng số từ danh sách giá trị và trọng số tương ứng.

    Hàm này nhận vào một danh sách các giá trị (ví dụ: điểm số) và một danh sách
    trọng số tương ứng, sau đó tính toán điểm trung bình có trọng số. Mỗi giá trị
    sẽ được nhân với trọng số của nó, tổng các tích này được chia cho tổng trọng số.

    Args:
        values (list of float): Danh sách các giá trị cần tính trung bình.
                                Ví dụ: [8.5, 7.0, 9.0] (điểm số)
        weights (list of float): Danh sách các trọng số tương ứng với từng giá trị.
                                 Ví dụ: [0.3, 0.3, 0.4] (30%, 30%, 40%)
                                 Phải có cùng độ dài với values.

    Returns:
        float: Điểm trung bình có trọng số, làm tròn đến 2 chữ số thập phân.
               Trả về 0.0 nếu tổng trọng số bằng 0 (tránh chia cho 0).

    Raises:
        ValueError: Nếu danh sách values hoặc weights rỗng, hoặc độ dài không khớp.

    Example:
        >>> calculate_weighted_average([8.5, 7.0, 9.0], [0.3, 0.3, 0.4])
        8.25
        >>> calculate_weighted_average([10, 8, 6], [1, 2, 1])
        7.5
    """
    # Kiểm tra đầu vào: đảm bảo cả hai danh sách đều không rỗng
    if not values or not weights:
        raise ValueError("Danh sách values và weights không được rỗng")
    
    # Kiểm tra độ dài: hai danh sách phải có cùng số phần tử
    if len(values) != len(weights):
        raise ValueError(f"Số lượng giá trị ({len(values)}) phải bằng số lượng trọng số ({len(weights)})")
    
    # Khởi tạo biến để lưu tổng tích (giá trị × trọng số) và tổng trọng số
    weighted_sum = 0.0  # Tổng của (giá trị × trọng số)
    total_weight = 0.0  # Tổng của tất cả trọng số
    
    # Duyệt qua từng cặp (giá trị, trọng số) để tính toán
    for value, weight in zip(values, weights):
        # Nhân mỗi giá trị với trọng số tương ứng và cộng vào tổng
        weighted_sum += value * weight
        
        # Cộng trọng số vào tổng trọng số để dùng làm mẫu số
        total_weight += weight
    
    # Xử lý trường hợp đặc biệt: nếu tổng trọng số bằng 0, trả về 0 để tránh lỗi chia cho 0
    if total_weight == 0:
        return 0.0
    
    # Tính điểm trung bình có trọng số: tổng tích chia cho tổng trọng số
    # Làm tròn đến 2 chữ số thập phân để dễ đọc
    result = weighted_sum / total_weight
    return round(result, 2)


# Ví dụ sử dụng hàm
if __name__ == "__main__":
    # Ví dụ 1: Tính điểm trung bình môn học với các hệ số khác nhau
    diem_kiem_tra = [8.5, 7.0, 9.0]
    he_so = [0.3, 0.3, 0.4]  # Kiểm tra 30%, Giữa kỳ 30%, Cuối kỳ 40%
    diem_trung_binh = calculate_weighted_average(diem_kiem_tra, he_so)
    print(f"Điểm trung bình môn học: {diem_trung_binh}")
    
    # Ví dụ 2: Tính điểm trung bình với trọng số đơn giản
    diem = [10, 8, 6]
    trong_so = [1, 2, 1]
    ket_qua = calculate_weighted_average(diem, trong_so)
    print(f"Điểm trung bình: {ket_qua}")

