for i in range(1,6):
    for j in range(i):
        print(i+j,end=" ")
    print()
    

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []  # 1:N relationship with Branch

    def add_branch(self, branch):
        self.branches.append(branch)


class Branch:
    def __init__(self, branch_code, branch_name, branch_address, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_address = branch_address
        self.bank_code = bank_code  # FK referencing Bank


class Customer:
    def __init__(self, customer_id, customer_name, customer_phone, customer_address):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_phone = customer_phone
        self.customer_address = customer_address


class Account:
    def __init__(self, account_no, acc_type, balance, branch_code):
        self.account_no = account_no
        self.acc_type = acc_type
        self.balance = balance
        self.branch_code = branch_code  # FK referencing Branch


class Loan:
    def __init__(self, loan_id, loan_type, loan_amount, branch_code):
        self.loan_id = loan_id
        self.loan_type = loan_type
        self.loan_amount = loan_amount
        self.branch_code = branch_code  # FK referencing Branch


class AccountHolder:
    def __init__(self, customer_id, account_no, ownership_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.account_no = account_no        # PK / FK referencing Account
        self.ownership_role = ownership_role


class LoanBorrower:
    def __init__(self, customer_id, loan_id, borrower_role="Primary"):
        self.customer_id = customer_id      # PK / FK referencing Customer
        self.loan_id = loan_id              # PK / FK referencing Loan
        self.borrower_role = borrower_role

