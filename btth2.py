class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {cls.max_profiles}")

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
        else:
            self.profiles.append(profile_name)
            print(f"Thêm Profile thành công: {profile_name}")

    def upgrade_plan(self, new_plan):
        if new_plan in ["Basic", "Standard", "Premium"]:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công: {self.__plan}")
        else:
            print("Gói cước không hợp lệ")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.__plan}")
        print(f"Profiles: {', '.join(self.profiles) if self.profiles else 'Chưa có'}")


def main():
    current_account = None
    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            email = input("Nhập Email: ")
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
            current_account = NetflixAccount(email)
            while True:
                try:
                    pwd = input("Nhập mật khẩu (>=6 ký tự): ")
                    current_account.password = pwd
                    break
                except ValueError as e:
                    print(e)
            print("Đăng ký tài khoản thành công!")

        elif choice == "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            profile_name = input("Nhập tên Profile mới: ")
            current_account.add_profile(profile_name)

        elif choice == "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            print("Các gói cước: Basic, Standard, Premium")
            new_plan = input("Chọn gói cước mới: ")
            current_account.upgrade_plan(new_plan)

        elif choice == "5":
            new_limit = int(input("Nhập giới hạn Profile mới: "))
            NetflixAccount.update_max_profiles(new_limit)

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-6.")


if __name__ == "__main__":
    main()
