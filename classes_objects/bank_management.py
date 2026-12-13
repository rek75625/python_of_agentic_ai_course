class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
        
    def find_branch(self, branch_name):
        for branch in self.branches:
            if branch.branch_name == branch_name:
                return branch
        return None
        
    def remove_branch(self, branch_name):
        branch = self.find_branch(branch_name)

        if branch:
            self.branches.remove(branch)
            return True
        return False

    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(
            f"The bank head office is {self.bank_name} ({self.bank_code}), "
            f"located at {self.head_office_address}, with the following branches: {branch_list}"
        )


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank

    def branch_metadata(self):
        print(
            f"{self.branch_name} ({self.branch_code}) is located at "
            f"{self.branch_address} with head bank code {self.bank_code}"
        )
    
    def update_address(self,address):
        self.branch_address = address


# --- Execution ---
bank = Bank(
    bank_code="RWP001",
    bank_name="JS Bank",
    head_office_address="Chur Chowk Rawalpindi Cantt RWP",
)

kss_branch = Branch(
    branch_code="RWP00101",
    branch_name="JS Bank-Khayaban Branch",
    branch_address="Khayaban-e-Sir Syed Rwp",
    bank_code=bank.bank_code,
)
sadar_branch = Branch(
    branch_code="RWP00102",
    branch_name="JS Bank-Saddar Branch",
    branch_address="Saddar Rwp",
    bank_code=bank.bank_code,
)
pindora_branch = Branch(
    branch_code="RWP00103",
    branch_name="JS Bank-Pindora Branch",
    branch_address="Pindora Rwp",
    bank_code=bank.bank_code,
)

for branch in (kss_branch, sadar_branch, pindora_branch):
    bank.add_branch(branch)

print("\n")
kss_branch.branch_metadata()
sadar_branch.branch_metadata()
pindora_branch.branch_metadata()

divider = "#" + "=" * 125 + "#"
print(f"\n{divider}\n")
bank.bank_metadata()
print(f"\n{divider}\n")


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address

    def customer_metadata(self):
        print(
            f"{self.customer_name} has customer ID {self.customer_id}, "
            f"phone number {self.customer_phone}, and address {self.customer_address}"
        )
    def updatePhoneNo(self,phoneNumber):
        self.customer_phone = phoneNumber
        
    def updateAddress(self,address):
        self.customer_address = address


customer1 = Customer(
    customer_id="cust01",
    customer_name="Ali Raza",
    customer_phone="0345-1234567",
    customer_address="Sector I-10, Islamabad",
)
customer1.customer_metadata()

customer2 = Customer(
    customer_id="cust02",
    customer_name="Bilal Ahmed",
    customer_phone="0312-1234567",
    customer_address="Satellite Town, Rawalpindi",
)
customer2.customer_metadata()

customer3 = Customer(
    customer_id="cust03",
    customer_name="Sara Khan",
    customer_phone="0320-1234567",
    customer_address="F-7 Markaz, Islamabad",
)
customer3.customer_metadata()

print()
print("#" + "=" * 125 + "#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.__account_no = account_no
        self.__acc_type = acc_type
        self.__balance = float(balance)  # Ensures balance is always numeric
        self.branch_code = branch_code   # FK referencing Branch

    def acc_metadata(self):
        print(
            f"Account Type: {self.__acc_type} | Account No: {self.__account_no} | "
            f"Balance: Rs. {self.__balance:,.2f} | Branch Code: {self.branch_code}"
        )
    @property
    def account_no(self):
        return self.__account_no

    def deposit(self, amount):
        amount = float(amount)

        if amount <= 0:
            print("Deposit amount must be greater than Rs. 0.")
            return False
        
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than Rs. 0.")
            return False
        elif amount > self.__balance:
            print("You can't withdraw; your balance is insufficient.")
            return False
        else:
            self.__balance -= amount
            print(f"Withdrew Rs. {amount:,.2f}. Remaining Balance: Rs. {self.__balance:,.2f}")
            return True

    def get_balance(self):
        return self.__balance
    
    def get_acctype(self):
        return self.__acc_type
    
    def set_acctype(self,acc_type):
        self.__acc_type = acc_type
    
    def transfer(self, target_account, amount):
        if self.withdraw(amount):
            if target_account.deposit(amount):
                print("Transfer successful!")
                return True

        return False


# --- Execution ---
acc1 = Account(account_no="acc01", acc_type="Savings", balance=1000000000, branch_code=kss_branch.branch_code)
acc1.acc_metadata()

acc2 = Account(account_no="acc02", acc_type="Current", balance=5000000, branch_code=sadar_branch.branch_code)
acc2.acc_metadata()

acc3 = Account(account_no="acc03", acc_type="Savings", balance=900000, branch_code=pindora_branch.branch_code)
acc3.acc_metadata()

amount = float(input("Enter amount: "))
option = int(input("Enter option (1: acc2 -> acc1, 2: acc1 -> acc2): "))

if option == 1:
    acc2.transfer(acc1, amount)
elif option == 2:
    acc1.transfer(acc2, amount)
else:
    print("Invalid option! Choose 1 or 2.")

divider = "#" + "=" * 125 + "#"
print(f"\n{divider}\n")

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.__loan_id = loan_id
        self.__loan_type = loan_type
        self.__loan_amount = float(loan_amount)  # Ensures loan amount is numeric
        self.branch_code = branch_code           # FK referencing Branch

    def loan_metadata(self):
        print(
            f"Loan Type: {self.__loan_type} | Loan ID: {self.__loan_id} | "
            f"Amount: Rs. {self.__loan_amount:,.2f} | Branch Code: {self.branch_code}"
        )
    @property
    def loan_id(self):
        return self.__loan_id
    
    def loan_amount(self):
        return self.__loan_amount
    
    def loan_type(self):
        return self.__loan_type
    
    def repay_loan(self, amount):
        amount = float(amount)

        if amount <= 0:
            print("Repayment must be greater than zero.")
            return False

        if amount > self.__loan_amount:
            print("Repayment exceeds outstanding loan.")
            return False

        self.__loan_amount -= amount
        return True


# --- Execution ---
loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount=750_000, branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan1.repayOrInInstatement(50000)

loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount=340_000, branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan2.repayOrInInstatement(34000)

loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount=1_050_000, branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
loan3.repayOrInInstatement(55000)

divider = "#" + "=" * 125 + "#"
print(f"\n{divider}\n")


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role

    def acc_holder_metadata(self):
        print(
            f"Ownership Role: {self.ownership_role} | "
            f"Customer ID: {self.customer_id} | Account No: {self.account_no}"
        )
    
    def change_ownership(self, ownership):
        if self.ownership_role == "Primary":
            self.ownership_role = ownership
            return True

        return False


# --- Execution ---
acc_holder1 = AccountHolder(
    customer_id=customer1.customer_id,
    account_no=acc1.account_no,
    ownership_role="Joint",
)
acc_holder1.acc_holder_metadata()

acc_holder2 = AccountHolder(
    customer_id=customer2.customer_id,
    account_no=acc2.account_no,
    ownership_role="Primary",
)
acc_holder2.acc_holder_metadata()

acc_holder3 = AccountHolder(
    customer_id=customer3.customer_id,
    account_no=acc3.account_no,
    ownership_role="Primary",
)
acc_holder3.acc_holder_metadata()

divider = "#" + "=" * 125 + "#"
print(f"\n{divider}\n")


# 2. Cleaned-up LoanBorrower class and instances:
class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

    def loan_borrower_metadata(self):
        print(
            f"Borrower Role: {self.borrower_role} | "
            f"Customer ID: {self.customer_id} | Loan ID: {self.loan_id}"
        )
        
    def change_borrower_role(self, borrower_role):
        allowed_roles = ["Primary", "Joint"]

        if borrower_role not in allowed_roles:
            return False

        self.borrower_role = borrower_role
        return True

# --- Execution ---
loan_borrower1 = LoanBorrower(
    customer_id=customer1.customer_id,
    loan_id=loan1.loan_id,
    borrower_role="Primary",
)
loan_borrower1.loan_borrower_metadata()

loan_borrower2 = LoanBorrower(
    customer_id=customer2.customer_id,
    loan_id=loan2.loan_id,
    borrower_role="Primary",
)
loan_borrower2.loan_borrower_metadata()

loan_borrower3 = LoanBorrower(
    customer_id=customer3.customer_id,
    loan_id=loan3.loan_id,
    borrower_role="Primary",
)
loan_borrower3.loan_borrower_metadata()


import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)

cur.execute("""
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
""")

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara", "Kamran", "Bilal", "Abubakr"]
scores = [120, 95, 150, 90, 85, 80, 110, 100, 130]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

cur.execute("SELECT * FROM players")
print(cur.fetchall())

con.close()

