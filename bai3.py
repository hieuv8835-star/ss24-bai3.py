import re


class MemberCard:
    # Class attribute
    point_value_vnd = 1000

    def __init__(self, card_id, customer_name):
        self.card_id = card_id
        self.customer_name = customer_name
        self.__points = 0
        self.__tier = "Standard"

    # -------- PROPERTY (READ ONLY) --------
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # -------- STATIC METHOD --------
    @staticmethod
    def is_valid_card_id(card_id):
        pattern = r"^RC\d{2}$"
        return bool(re.match(pattern, card_id))

    # -------- CLASS METHOD --------
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    # -------- BUSINESS METHOD --------
    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            return

        earned = bill_amount // 10000
        self.__points += earned

        if self.__points >= 100:
            self.__tier = "VIP"

        return earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Không thể đổi điểm!")
            return

        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            return

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd

        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")


# ================== DATABASE ==================
cards_database = []


# ================== HELPER ==================
def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


# ================== MAIN MENU ==================
def main():
    while True:
        print("\n===== RIKKEI COFFEE MEMBER SYSTEM =====")
        print("1. Xem danh sách thẻ")
        print("2. Đăng ký thẻ mới")
        print("3. Tích điểm")
        print("4. Đổi điểm")
        print("5. Cập nhật tỷ giá")
        print("6. Thoát")

        try:
            choice = int(input("Chọn chức năng (1-6): "))
        except ValueError:
            print("Vui lòng nhập số từ 1-6!")
            continue

        # ========== 1 ==========
        if choice == 1:
            if not cards_database:
                print("Chưa có thẻ nào.")
            else:
                for i, c in enumerate(cards_database, 1):
                    print(f"{i}. Mã: {c.card_id} | Tên: {c.customer_name} | "
                          f"Điểm: {c.points} | Hạng: {c.tier}")

        # ========== 2 ==========
        elif choice == 2:
            card_id = input("Nhập mã thẻ: ").strip().upper()
            name = input("Nhập tên khách hàng: ").strip().title()

            if find_card(card_id):
                print("Mã thẻ đã tồn tại trong hệ thống!")
                continue

            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ!")
                continue

            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)

            print("Đăng ký thành công!")
            print(f"Mã: {new_card.card_id}")
            print(f"Tên: {new_card.customer_name}")
            print(f"Điểm: {new_card.points}")
            print(f"Hạng: {new_card.tier}")

        # ========== 3 ==========
        elif choice == 3:
            card_id = input("Nhập mã thẻ: ").strip().upper()
            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            try:
                bill = int(input("Nhập tổng tiền hóa đơn: "))
            except ValueError:
                print("Hóa đơn không hợp lệ!")
                continue

            earned = card.earn_points(bill)

            print(f"Khách hàng: {card.customer_name}")
            print(f"Hóa đơn: {bill} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")

        # ========== 4 ==========
        elif choice == 4:
            card_id = input("Nhập mã thẻ: ").strip().upper()
            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            try:
                use = int(input("Nhập số điểm muốn dùng: "))
            except ValueError:
                print("Dữ liệu không hợp lệ!")
                continue

            card.redeem_points(use)

        # ========== 5 ==========
        elif choice == 5:
            try:
                new_rate = int(input("Nhập tỷ giá mới: "))
                MemberCard.update_point_value(new_rate)
                print("Cập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: {MemberCard.point_value_vnd} VNĐ")
            except ValueError:
                print("Giá trị không hợp lệ!")

        # ========== 6 ==========
        elif choice == 6:
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()