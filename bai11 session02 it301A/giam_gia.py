FLOOR_PRICE = 1000


def discounted_price(price, percent):
    if not isinstance(percent, int) or isinstance(percent, bool) or not (1 <= percent <= 90):
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

   
    raw_discounted = (price * (100 - percent)) // 100
    rounded_thousand = (raw_discounted // 1000) * 1000
    return max(FLOOR_PRICE, rounded_thousand)


def apply_discount_in_place(prices, percent):
    
    if not isinstance(percent, int) or isinstance(percent, bool) or not (1 <= percent <= 90):
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    
    for idx in range(len(prices)):
        prices[idx] = discounted_price(prices[idx], percent)
    return None


def discounted_copy(prices, percent):
    if not isinstance(percent, int) or isinstance(percent, bool) or not (1 <= percent <= 90):
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    result = []
    for price in prices:
        result.append(discounted_price(price, percent))
    return result


def total_after_discount(prices, percent):
    if not isinstance(percent, int) or isinstance(percent, bool) or not (1 <= percent <= 90):
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total


if __name__ == "__main__":
    sample_prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(sample_prices, 15)
    print(f"Xem trước: {preview} | giá gốc: {sample_prices}")
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(sample_prices, 15))

    return_val = apply_discount_in_place(sample_prices, 15)
    print("Áp dụng tại chỗ trả về:", return_val)
    print("Giá sau khi áp dụng:", sample_prices)

    empty_prices = []
    print("Gian hàng trống:", discounted_copy(empty_prices, 15), total_after_discount(empty_prices, 15))

    try:
        discounted_price(100000, 95)
    except ValueError as exc:
        print("Giảm 95%:", exc)