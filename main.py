class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()




class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()



class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)
    
    def bank_metadata(self):
        branch_list = [f"{b.branch_name} ({b.branch_code})" for b in self.branches]
        print(f"The bank head office is {self.bank_name} ({self.bank_code}) has been located at {self.head_office_address} with follow Branches: {branch_list}")
        
bank = Bank(bank_code="RWP001",bank_name="JS Bank",head_office_address="Chur Chowk Rawalpindi Cantt RWP")

class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank   
    def branchMetaData(self):
        print(f"This is {self.branch_name} ({self.branch_code}) is located at {self.branch_address} has head bank code is {self.bank_code}")

kss_branch = Branch(branch_code="RWP00101",branch_name="JS Bank-Khayaban Branch",branch_address="Khayaban-e-Sir Syed Rwp",bank_code="RWP001")
sadar_branch = Branch(branch_code="RWP00102",branch_name="JS Bank-Saddar Branch",branch_address="Sadaar Rwp",bank_code="RWP001")
pindora_branch = Branch(branch_code="RWP00103",branch_name="JS Bank-Pindora Branch",branch_address="Pindora Rwp",bank_code="RWP001")
bank.add_branch(kss_branch)
bank.add_branch(sadar_branch)
bank.add_branch(pindora_branch)
print()
print()
kss_branch.branchMetaData()
sadar_branch.branchMetaData()
pindora_branch.branchMetaData()
print()
print("#=============================================================================================================================#")
print()
bank.bank_metadata()
print()
print("#=============================================================================================================================#")
print()

class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address
    def customer_metadata(self):
        print(f"{self.customer_name} has customer id is {self.customer_id} with his phone number is  {self.customer_phone} with true identity {self.customer_address}")

customer1 = Customer(customer_id="cust01", customer_name="Asim Munir Khabees", customer_phone="0345-1234567", customer_address="Yahoudi Agent")
customer1.customer_metadata()
customer2 = Customer(customer_id="cust02", customer_name="Diesel Engine Fazal", customer_phone="0312-1234567", customer_address="America Agent")
customer2.customer_metadata()
customer3 = Customer(customer_id="cust03", customer_name="Hafeez Naeem Khanzeer", customer_phone="0320-1234567", customer_address="British Agent")
customer3.customer_metadata()
print()
print("#=============================================================================================================================#")
print()


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch
    def acc_metadata(self):
        print(f"This account type is {self.acc_type} has account number is {self.account_no} with Rs. {self.balance} and branch code is {self.branch_code}")

acc1 = Account(account_no="acc01", acc_type="Savings", balance="1000000000", branch_code=kss_branch.branch_code)
acc1.acc_metadata()
acc2 = Account(account_no="acc02", acc_type="Current", balance="5000000", branch_code=sadar_branch.branch_code)
acc2.acc_metadata()
acc3 = Account(account_no="acc03", acc_type="Savings", balance="900000", branch_code=pindora_branch.branch_code)
acc3.acc_metadata()
print()
print("#=============================================================================================================================#")
print()

class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch
    def loan_metadata(self):
        print(f"It is a {self.loan_type} with loan id is {self.loan_id} has {self.loan_amount} amount as loan from this branch code {self.branch_code}")

loan1 = Loan(loan_id="loan01", loan_type="House Loan", loan_amount="750000", branch_code=kss_branch.branch_code)
loan1.loan_metadata()
loan2 = Loan(loan_id="loan02", loan_type="Business Loan", loan_amount="340000", branch_code=sadar_branch.branch_code)
loan2.loan_metadata()
loan3 = Loan(loan_id="loan03", loan_type="OTP Loan", loan_amount="1050000", branch_code=pindora_branch.branch_code)
loan3.loan_metadata()
print()
print("#=============================================================================================================================#")
print()

class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role
    def acc_holder_metadata(self):
        print(f"This is a {self.ownership_role} account with customer id is {self.customer_id} with {self.account_no}")

acc_holder1 =AccountHolder(customer_id=customer1.customer_id, account_no=acc1.account_no, ownership_role="Joint")
acc_holder1.acc_holder_metadata()
acc_holder2 =AccountHolder(customer_id=customer2.customer_id, account_no=acc2.account_no, ownership_role="Primary")
acc_holder2.acc_holder_metadata()
acc_holder3 =AccountHolder(customer_id=customer3.customer_id, account_no=acc3.account_no, ownership_role="Primary")
acc_holder3.acc_holder_metadata()
print()
print("#=============================================================================================================================#")
print()

class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role
    def acc_holder_metadata(self):
        print(f"A borrow loan is {self.borrower_role} with customer id is {self.customer_id} and loan id is  {self.loan_id}")

loan_borrower1 =LoanBorrower(customer_id=customer1.customer_id, loan_id=loan1.loan_id, borrower_role="Primary")
loan_borrower1.acc_holder_metadata()
loan_borrower2 =LoanBorrower(customer_id=customer2.customer_id, loan_id=loan2.loan_id, borrower_role="Primary")
loan_borrower2.acc_holder_metadata()
loan_borrower3 =LoanBorrower(customer_id=customer3.customer_id, loan_id=loan3.loan_id, borrower_role="Primary")
loan_borrower3.acc_holder_metadata()





