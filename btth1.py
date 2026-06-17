# Class Attributes:dùng chung

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000 #Phí giao dịch mặc định là 2,000 VND

    def __init__(self, account_number , account_name ):
        # self.account_number: Attributes | account_number: tham số
        if not self.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ!")
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    # 3. Tính Đóng Gói:

    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        cleaned = new_name.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = cleaned.upper()


    # 4. Class Method & Static Method:

    @staticmethod
    def validate_account_number(account_number: str):
        if account_number.isdigit() and len(account_number) == 10:
            return True
        else:
            return False
        

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if new_fee < 0:
            print('Phí giao dịch không được âm')
            return
        
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    # 5. Instance Methods :

    def deposit(self, amount):
        if amount <=0:
            print('ố tiền giao dịch phải lớn hơn 0')
            return
        self.__balance += amount
        print(f"""
Nạp tiền thành công: +{amount:,} VND
Số dư mới: {self.balance:,} VND""")
        

    def withdraw(self, amount):

        if amount <=0:
            print('ố tiền giao dịch phải lớn hơn 0')
            return
        
        total = amount + self.transaction_fee

        if self.__balance < total:
            print('Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch')
            print(f'Số dư mới: {self.balance:,} VND')
        else:
            self.__balance -= (amount + self.transaction_fee)

            print(f"""
Rút tiền thành công: -{amount:,} VND
Phí giao dịch: {self.transaction_fee:,} VND
Số dư mới: {self.balance:,} VND""")

    def display_info(self):
        print(f""" --- THÔNG TIN TÀI KHOẢN ---
Ngân hàng: {self.bank_name}
Số tài khoản: {self.account_number}
Tên chủ tài khoản: {self.account_name}
Số dư hiện tại: {self.__balance:,} VND
Phí giao dịch: {self.transaction_fee:,} VND
""")

# Instance Methods: thực hiện các hành động gắn với thuộc tính của đối tượng


def menu():
    current_account = None
    while True:
        choice = input("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): """)
        try: 
            choice = int(choice)
        except ValueError:
            print('Chức năng phải là số (1-6)!')
            continue

        match choice:
            case 1:
                print('--- MỞ TÀI KHOẢN MỚI ---')
                new_account = None
                number_bank_account = input('Nhập vào số TK: ').strip()
                account_new_name = input('Nhập vào tên TK: ').strip()
                if not BankAccount.validate_account_number(number_bank_account):
                    print('Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.')
                    continue

                if not account_new_name:
                    print("Tên tài khoản không được để trống")
                    continue 

                new_account = BankAccount(number_bank_account, account_new_name)
                current_account = new_account

            case 2:
                if current_account is None:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước')
                else:
                    current_account.display_info()

            case 3:
                if current_account is None:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước.')
                else:
                    while True:
                        choice_transaction = input("""
--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1-2): """)
                        try:
                            choice_transaction = int(choice_transaction)
                        except ValueError:
                            print('Lựa chọn phải là số (1-2)!')
                            continue
                        
                        if choice_transaction == 1:
                            try:
                                top_up = int(input('Nhập số tiền giao dịch: '))
                            except ValueError:
                                print('Số tiền giao dịch phải là số nguyên lớn hơn 0!')
                                continue
                            else:
                                current_account.deposit(top_up)
                                break
                        
                        if choice_transaction == 2:
                            try:
                                translater = int(input('Nhập số tiền giao dịch: '))
                            except ValueError:
                                print('Số tiền giao dịch phải là số nguyên lớn hơn 0!')
                                continue
                            current_account.withdraw(translater)
                            break

                        print('Lựa chọn không hợp lệ!')
                        continue
            case 4:
                if current_account is None:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước')
                else:
                    print('--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---')
                    new_name = input('Nhập tên mới: ').strip().upper()
                    current_account.account_name = new_name
                    print(f'Cập nhật thành công. Tên mới: {current_account.account_name}')
            case 5:
                print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f'Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND')
                try:
                    new_fee = input('Nhập phí giao dịch mới: ')
                    BankAccount.update_transaction_fee(new_fee)
                    print(f'Đã cập nhật phí giao dịch toàn bộ hệ thống thành {new_fee:,} VND')
                except ValueError:
                    print('Phí giao dịch không hợp lệ')
            case 6:
                print('Cảm ơn bạn đã sử dụng Vietcombank Digibank!')
                break
            case _:
                print('Lựa chọn không hợp lệ!')
            
menu()