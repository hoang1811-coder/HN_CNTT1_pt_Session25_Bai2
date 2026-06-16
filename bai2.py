# code triển khai
class NetflixAccount:
    """
    Netflix Account Manager

    @property:
    - password: Chỉ cho phép đọc dưới dạng ********
    - plan: Chỉ đọc, không cho sửa trực tiếp
    - password.setter: Kiểm tra độ dài mật khẩu

    @staticmethod:
    - validate_email(): Kiểm tra email hợp lệ

    @classmethod:
    - update_max_profiles(): Cập nhật giới hạn profile toàn hệ thống
    """

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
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

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(
                "Đã đạt giới hạn số lượng Profile trên tài khoản này"
            )
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm Profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")

        if self.profiles:
            print("Danh sách Profiles:")
            for index, profile in enumerate(
                self.profiles, start=1
            ):
                print(f"{index}. {profile}")
        else:
            print("Danh sách Profiles: Trống")


current_account = None

while True:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")

    choice = input("Chọn chức năng (1-6): ").strip()

    if choice == "1":
        print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")

        email = input("Nhập email: ").strip()

        if not NetflixAccount.validate_email(email):
            print(
                "Email không hợp lệ, vui lòng chứa "
                "ký tự '@' và '.'"
            )
            continue

        account = NetflixAccount(email)

        while True:
            password = input("Nhập mật khẩu: ")

            try:
                account.password = password
                break

            except ValueError as e:
                print(e)

        current_account = account

        print("Đăng ký tài khoản thành công!")

    elif choice == "2":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        current_account.display_info()

    elif choice == "3":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        print("\n--- THÊM PROFILE ---")

        profile_name = input(
            "Nhập tên Profile: "
        ).strip()

        if not profile_name:
            print("Tên Profile không được để trống")
            continue

        current_account.add_profile(profile_name)

    elif choice == "4":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        print("\n--- NÂNG CẤP GÓI CƯỚC ---")
        print("1. Basic")
        print("2. Standard")
        print("3. Premium")

        option = input(
            "Chọn gói cước: "
        ).strip()

        if option == "1":
            current_account.upgrade_plan("Basic")

        elif option == "2":
            current_account.upgrade_plan("Standard")

        elif option == "3":
            current_account.upgrade_plan("Premium")

        else:
            print("Lựa chọn không hợp lệ")

    elif choice == "5":
        print(
            "\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---"
        )

        print(
            f"Giới hạn hiện tại: "
            f"{NetflixAccount.max_profiles}"
        )

        try:
            new_limit = int(
                input(
                    "Nhập giới hạn Profile mới: "
                )
            )

            if new_limit <= 0:
                print(
                    "Giới hạn Profile phải lớn hơn 0"
                )
                continue

            NetflixAccount.update_max_profiles(
                new_limit
            )

            print(
                "Đã cập nhật giới hạn "
                f"Profile toàn hệ thống thành "
                f"{new_limit}"
            )

        except ValueError:
            print("Dữ liệu không hợp lệ")

    elif choice == "6":
        print(
            "Cảm ơn bạn đã sử dụng "
            "Netflix Account Manager!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ")