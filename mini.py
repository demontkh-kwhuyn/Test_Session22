import logging


# 1. CẤU HÌNH LOGGING: Thay đổi level thành DEBUG để bắt được mọi luồng chạy
logging.basicConfig(
    level=logging.DEBUG, 
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)




def get_discount_rate(tier: str, quantity: int) -> float:
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng sản phẩm."""
    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}")
    
    # CLEAN CODE: Xử lý ngoại lệ chặt chẽ, chặn đứng dữ liệu sai ngay từ đầu
    if quantity <= 0:
        logger.error(f"Lỗi đầu vào: Số lượng sản phẩm ({quantity}) không hợp lệ!")
        raise ValueError("Quantity must be positive")


    # Xác định tỷ lệ chiết khấu cơ bản
    tier = tier.lower().strip()  # Tối ưu thêm: Tránh lỗi chữ hoa/khoảng trắng
    if tier == "silver":
        rate = 0.05
    elif tier == "gold":
        rate = 0.10
    elif tier == "diamond":
        rate = 0.15
    else:
        rate = 0.0
        
    #  Thay đổi từ gán bằng (=) sang cộng dồn (+=)
    if quantity >= 50:
        rate += 0.05      
        logger.debug(f"Đại lý đạt mốc số lượng >= 50. Thưởng thêm 5% chiết khấu. Tổng rate: {rate}")
        
    return rate




def calculate_agency_total(price: float, quantity: int, tier: str) -> float:
    """Tính tổng tiền sau chiết khấu cho đại lý."""
    if price < 0:
        logger.error(f"Lỗi đầu vào: Đơn giá âm ({price})")
        raise ValueError("Đơn giá không được âm")
        
    # Hàm get_discount_rate sẽ tự động ném lỗi nếu quantity <= 0
    rate = get_discount_rate(tier, quantity)
    
    final_price = price * (1 - rate) * quantity
    
    logger.info(f"Kết quả: Hạng {tier} | Số lượng {quantity} | Tổng tiền = {final_price}\n")
    return final_price




if __name__ == "__main__":
    print("--- BẮT ĐẦU CHẠY KIỂM THỬ HỆ THỐNG ---\n")
    
    # Case 1: Kiểm tra lỗi logic biên (Mua 50 sản phẩm Gold)
    # Kỳ vọng: Rate = 10% + 5% = 15%. Tổng tiền = 100 * (1 - 0.15) * 50 = 4250.0
    try:
        calculate_agency_total(100, 50, "gold")
    except Exception as e:
        logger.exception(f"Case 1 gặp lỗi bất ngờ: {e}")


    # Case 2: Kiểm tra lỗi dữ liệu đầu vào (Số lượng âm)
    # Kỳ vọng: Hệ thống ném ra lỗi ValueError và dừng tính toán một cách an toàn.
    try:
        calculate_agency_total(100, -5, "silver")
    except ValueError as e:
        logger.warning(f"Hệ thống đã chặn thành công dữ liệu sai: {e}")
