"""Sổ lượt dùng mã khuyến mãi Xanh SM: mỗi mã có số lượt tối đa, mỗi khách chỉ dùng một mã một lần."""


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, chữ in hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        self.uses = {}
        self.uses_pair = set()

    def add_code(self, code, max_uses):
        """Thêm mã với số lượt tối đa; trả dòng thông báo."""
        index = normalize(code)
        if max_uses < 1:
            return f"Số lượt không hợp lệ: {max_uses}"

        if index in self.uses:
            return f"Mã đã tồn tại: {index}"

        self.uses[index] = max_uses
        return f"Đã thêm mã {index} ({max_uses} lượt)"

    def use(self, customer, code):
        """Khách dùng mã; trả dòng thông báo. Chỉ trừ lượt khi áp dụng thành công."""
        index_customer = normalize(customer)
        index_code = normalize(code)

        if index_code not in self.uses:
            return f"Mã không tồn tại: {index_code}"

        pair = (index_customer, index_code)
        if pair in self.uses_pair:
            return f"{index_customer} đã dùng mã {index_code}"

        rem_count = self.uses[index_code]
        if rem_count <= 0:
            return f"Mã {index_code} đã hết lượt"

        rem_count -= 1
        self.uses[index_code] = rem_count
        self.uses_pair.add(pair)
        return f"Áp dụng {index_code} cho {index_customer} (còn {rem_count} lượt)"

    def remaining(self, code):
        """Số lượt còn lại của mã; mã không có thì trả -1."""
        norm_code = normalize(code)
        return self.uses.get(norm_code, -1)


if __name__ == "__main__":
    book = PromoBook()
    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))
    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))
    print("Còn lại:", book.remaining("XANH50"), book.remaining("TET2026"))