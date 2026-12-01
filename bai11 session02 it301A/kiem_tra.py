from giam_gia import (
    apply_discount_in_place,
    discounted_copy,
    discounted_price,
    total_after_discount,
)


def run_tests():
    
    for bad_percent in [0, 91, 95, -5]:
        for fn in (
            lambda p=bad_percent: discounted_price(100000, p),
            lambda p=bad_percent: apply_discount_in_place([100000], p),
            lambda p=bad_percent: discounted_copy([100000], p),
            lambda p=bad_percent: total_after_discount([100000], p),
        ):
            try:
                fn()
                assert False, f"Ky vong ValueError cho percent={bad_percent}"
            except ValueError as exc:
                assert str(exc) == "Phần trăm giảm phải từ 1 đến 90."

   
    assert discounted_price(259000, 15) == 220000
    assert discounted_price(99000, 15) == 84000
    assert discounted_price(1500, 15) == 1000
    assert discounted_price(1000, 90) == 1000

   
    original = [259000, 99000, 1490000, 1500]
    snapshot = list(original)
    copied = discounted_copy(original, 15)
    assert copied == [220000, 84000, 1266000, 1000]
    assert original == snapshot
    assert copied is not original

   
    in_place_target = list(original)
    ret = apply_discount_in_place(in_place_target, 15)
    assert ret is None
    assert in_place_target == [220000, 84000, 1266000, 1000]
    assert total_after_discount(snapshot, 15) == 1571000

    empty = []
    assert apply_discount_in_place(empty, 15) is None
    assert empty == []
    assert discounted_copy(empty, 15) == []
    assert total_after_discount(empty, 15) == 0

    print("Tat ca cac kiem thu deu dat!")


if __name__ == "__main__":
    run_tests()