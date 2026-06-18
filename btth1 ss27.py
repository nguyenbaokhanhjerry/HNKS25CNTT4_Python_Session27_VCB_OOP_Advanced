from abc import ABC, abstractmethod
class BaseAccount(ABC):
    bank_name = "Vietcombank"
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = balance
    @property
    def balance(self):
        return self.__balance
    def _set_balance(self, amount):
        self.__balance = amount
    @property
    def owner_name(self):
        return self.__owner_name
    @owner_name.setter
    def owner_name(self, name):
        self.__owner_name = " ".join(name.upper().split())
    @abstractmethod
    def deposit(self, amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass
    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10
    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name
    def show_info(self):
        print("=" * 40)
        print("Bank:", self.bank_name)
        print("Account Number:", self.account_number)
        print("Owner:", self.owner_name)
        print(f"Balance: {self.balance:,.0f} VND")
        print("=" * 40)
class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, balance, interest_rate):
        super().__init__(account_number,owner_name,balance)
        self.interest_rate = interest_rate
    def deposit(self, amount):
        self._set_balance(self.balance + amount)
        print("Deposit successful!")
    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee
        if total > self.balance:
            print("Insufficient balance!")
            return
        self._set_balance(self.balance - total)
        print("Withdraw successful!")
        print(f"Penalty fee: {fee:,.0f} VND")
    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)
        print(f"Interest: {interest:,.0f} VND")
class CreditAccount(BaseAccount):
    def __init__(self,account_number,owner_name,balance,credit_limit):
        super().__init__(account_number,owner_name,balance)
        self.credit_limit = credit_limit
    def deposit(self, amount):
        self._set_balance(self.balance + amount)
        print("Deposit successful!")
    def withdraw(self, amount):
        if self.balance - amount < -self.credit_limit:
            print("Over credit limit!")
            return
        self._set_balance(self.balance - amount)
        print("Withdraw successful!")
class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5_000_000:
            cashback = amount * 0.01
            self._set_balance(self.balance + cashback)
            print(f"Premium Cashback: {cashback:,.0f} VND")
class HybridAccount(SavingsAccount,
                    DigitalPremiumMixin):
    def deposit(self, amount):
        super().deposit(amount)
        self.cashback_reward(amount)
    def show_info(self):
        super().show_info()
        print(f"Interest Rate: {self.interest_rate*100:.2f}%")
class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND")
class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND")
def process_payment(payment_gateway, account, amount):
    try:
        payment_gateway.execute_pay(account, amount)
    except AttributeError:
        print("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp.")
def create_account(accounts):
    print("""
--- CHỌN LOẠI TÀI KHOẢN ---
1. Savings Account (Tài khoản Tiết kiệm)
2. Credit Account (Tài khoản Tín dụng)
3. Hybrid Account (Tài khoản Đa năng)
""")
    choice = input("Chọn loại tài khoản (1-3): ")
    account_number = input("Nhập số tài khoản 10 chữ số: ")
    if not BaseAccount.validate_account_number(account_number):
        print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        return None
    owner_name = input("Nhập tên chủ tài khoản: ")
    balance = float(input("Nhập số dư ban đầu: "))
    match choice:
        case "1":
            interest_rate = float(
                input("Nhập lãi suất năm (ví dụ 0.05): ")
            )
            account = SavingsAccount(
                account_number,
                owner_name,
                balance,
                interest_rate
            )
            accounts.append(account)
            print("Mở tài khoản Tiết kiệm thành công!")
            print(f"Chủ tài khoản: {account.owner_name}")
            return account
        case "2":
            credit_limit = float(
                input("Nhập hạn mức tín dụng: ")
            )
            account = CreditAccount(
                account_number,
                owner_name,
                balance,
                credit_limit
            )
            accounts.append(account)
            print("Mở tài khoản Tín dụng thành công!")
            print(f"Chủ tài khoản: {account.owner_name}")
            return account
        case "3":
            interest_rate = float(
                input("Nhập lãi suất năm (ví dụ 0.05): ")
            )
            account = HybridAccount(
                account_number,
                owner_name,
                balance,
                interest_rate
            )
            accounts.append(account)
            print("\nMở tài khoản Hybrid thành công!")
            print(f"Chủ tài khoản: {account.owner_name}")
            return account
        case _:
            print("Lựa chọn không hợp lệ!")
            return None
def show_account(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản.")
        return
    print("--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    print(f"Loại tài khoản: {type(account).__name__}")
    print(f"Ngân hàng: {account.bank_name}")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Chủ tài khoản: {account.owner_name}")
    print(f"Số dư: {account.balance:,.0f} VND")
    if isinstance(account, (SavingsAccount, HybridAccount)):
        print(f"Lãi suất: {account.interest_rate * 100:.2f}% / năm")
    if isinstance(account, CreditAccount):
        print(f"Hạn mức tín dụng: {account.credit_limit:,.0f} VND")
    print("MRO")
    for cls in type(account).mro():
        print(cls.__name__)
def transaction(account):
    if account is None:
        print("Vui lòng mở tài khoản trước.")
        return
    print("""
--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
""")
    choice = input("Chọn giao dịch (1-2): ")
    amount = float(input("Nhập số tiền: "))
    match choice:
        case "1":
            account.deposit(amount)
            print("Nạp tiền thành công!")
            print(f"Số dư hiện tại: {account.balance:,.0f} VND")
        case "2":
            account.withdraw(amount)
            print(f"Số dư hiện tại: {account.balance:,.0f} VND")
        case _:
            print("Lựa chọn không hợp lệ!")
def apply_interest_menu(account):
    if account is None:
        print("Vui lòng mở tài khoản trước.")
        return
    if isinstance(account, (SavingsAccount, HybridAccount)):
        old_balance = account.balance
        account.apply_interest()
        interest = account.balance - old_balance
        print("--- TÍNH LÃI ĐỊNH KỲ ---")
        print(f"Số dư trước tính lãi: {old_balance:,.0f} VND")
        print(f"Lãi suất năm: {account.interest_rate * 100:.2f}%")
        print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
        print(f"Số dư mới: {account.balance:,.0f} VND")
    else:
        print("Tài khoản tín dụng không hỗ trợ tính lãi.")
def compare_accounts(accounts, current_account):
    if current_account is None:
        print("Vui lòng mở tài khoản trước.")
        return
    if len(accounts) < 2:
        print("Cần ít nhất 2 tài khoản để so sánh.")
        return
    print("--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN ---")
    print(
        f"Tài khoản hiện tại: {current_account.owner_name} "
        f"({current_account.balance:,.0f} VND)"
    )
    print("Danh sách tài khoản:")
    for i, account in enumerate(accounts, start=1):
        if account != current_account:
            print(
                f"{i}. {account.account_number} - "
                f"{account.owner_name} "
                f"({account.balance:,.0f} VND)"
            )
    index = int(input("\nChọn tài khoản để so sánh: ")) - 1
    if index < 0 or index >= len(accounts):
        print("Lựa chọn không hợp lệ!")
        return
    other_account = accounts[index]
    if other_account == current_account:
        print("Không thể chọn chính tài khoản hiện tại.")
        return
    print()
    if current_account < other_account:
        print("Kết quả: Số dư tài khoản hiện tại NHỎ HƠN tài khoản được chọn.")
    else:
        print("Kết quả: Số dư tài khoản hiện tại LỚN HƠN hoặc BẰNG tài khoản được chọn.")
    total = current_account + other_account
    print(f"Tổng số dư hai tài khoản: {total:,.0f} VND")
def payment_menu(current_account):
    if current_account is None:
        print("Vui lòng mở tài khoản trước.")
        return
    print("""
--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---
1. Thanh toán qua VNPay
2. Thanh toán qua Viettel Money
""")
    choice = input("Chọn cổng thanh toán (1-2): ")
    amount = float(input("Nhập số tiền hóa đơn: "))
    match choice:
        case "1":
            gateway = VNPayGateway()
        case "2":
            gateway = ViettelMoneyGateway()
        case _:
            print("Lựa chọn không hợp lệ!")
            return
    process_payment(gateway, current_account, amount)
def main():
    accounts = []
    current_account = None
    while True:
        print("""
===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng
4. Tích lũy / Áp dụng lãi suất định kỳ
5. Kiểm tra tính năng gộp tài khoản & So sánh
6. Thanh toán hóa đơn qua Cổng trung gian
7. Thoát chương trình
==============================================
""")
        choice = input("Chọn chức năng (1-7): ")
        match choice:
            case "1":
                account = create_account(accounts)
                if account is not None:
                    current_account = account
            case "2":
                show_account(current_account)
            case "3":
                transaction(current_account)
            case "4":
                apply_interest_menu(current_account)
            case "5":
                compare_accounts(accounts, current_account)
            case "6":
                payment_menu(current_account)
            case "7":
                print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
if __name__ == "__main__":
    main()