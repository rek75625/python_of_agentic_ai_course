
class Bank:
    def __init__(self, bank_code, bank_name, head_office_address):
        self.bank_code = bank_code
        self.bank_name = bank_name
        self.head_office_address = head_office_address
        self.branches = []

    def bankMetaData(self):
        branch_list = [
            f"{branch.branch_name} with {branch.branch_code} code"
            for branch in self.branches
        ]

        print(
            f"\nBank: {self.bank_name}\n"
            f"Bank Code: {self.bank_code}\n"
            f"Head Office: {self.head_office_address}\n"
            f"Branches: {branch_list}"
        )

    def add_branch(self, branch):
        if branch.bank_code != self.bank_code:
            print("This branch does not belong to this bank")
            return False

        if branch in self.branches:
            print("Branch already exists")
            return False

        self.branches.append(branch)
        return True

    def search_branch(self, branch):
        if branch in self.branches:
            return f"Branch found: {branch.branch_name}"

        return "Branch not found"

    def find_branch_by_name(self, branch_name):
        for branch in self.branches:
            if branch_name == branch.branch_name:
                return f"Branch found: {branch.branch_name}"

        return "Branch not found"

    def remove_branch(self, branch):
        if branch in self.branches:
            self.branches.remove(branch)
            return "Branch removed successfully"

        return "Branch not found"


class Branch:
    def __init__(self, branch_code, branch_name, branch_location, bank_code):
        self.branch_code = branch_code
        self.branch_name = branch_name
        self.branch_location = branch_location
        self.bank_code = bank_code

    def branchMetaData(self):
        print(
            f"\nBranch Name: {self.branch_name}\n"
            f"Branch Code: {self.branch_code}\n"
            f"Location: {self.branch_location}\n"
            f"Bank Code: {self.bank_code}"
        )

    def updateBranchAddress(self, address):
        self.branch_location = address


class Customer:
    def __init__(self, cust_id, cust_name, phone_no, address):
        self.cust_id = cust_id
        self.cust_name = cust_name
        self.phone_no = phone_no
        self.address = address

    def customerMetaData(self):
        print(
            f"\nCustomer Name: {self.cust_name}\n"
            f"Customer ID: {self.cust_id}\n"
            f"Phone: {self.phone_no}\n"
            f"Address: {self.address}"
        )

    def updatePhoneNo(self, phoneNo):
        self.phone_no = phoneNo

    def updateAddress(self, address):
        self.address = address


class Account:
    def __init__(self, acc_id, acc_type, acc_balance, branch_code):
        self.acc_id = acc_id
        self.acc_type = acc_type
        self.__acc_balance = float(acc_balance)
        self.branch_code = branch_code

    def accountMetaData(self):
        print(
            f"\nAccount Type: {self.acc_type}\n"
            f"Account ID: {self.acc_id}\n"
            f"Balance: {self.__acc_balance}\n"
            f"Branch Code: {self.branch_code}"
        )

    def get_balance(self):
        return self.__acc_balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Please enter a valid number")
            return False

        if amount < 500:
            print("Minimum deposit: 500")
            return False

        self.__acc_balance += amount
        print(f"Successfully deposited: {amount}")
        return True

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Please enter a valid numeric amount")
            return False

        if amount <= 0:
            print("Withdrawal amount must be greater than zero")
            return False

        if amount > self.__acc_balance:
            print("Insufficient balance")
            return False

        self.__acc_balance -= amount
        print(f"Successfully withdrawn: {amount}")
        return True

    def __credit_transfer(self, amount):
        self.__acc_balance += amount

    def transactions(self, beneficiary, amount):
        if self is beneficiary:
            print("Cannot transfer money to the same account")
            return False

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Invalid transfer amount")
            return False

        if amount < 500:
            print("Minimum transfer amount is 500")
            return False

        if self.withdraw(amount):
            beneficiary.__credit_transfer(amount)
            print(f"Successfully transferred {amount}")
            return True

        return False


class AccountHolder:
    def __init__(self, cust_id, acc_id, ownership="Primary"):
        self.cust_id = cust_id
        self.acc_id = acc_id
        self.ownership = ownership

    def accHolderMetaData(self):
        print(
            f"\nCustomer ID: {self.cust_id}\n"
            f"Account ID: {self.acc_id}\n"
            f"Account Holder: {self.ownership}"
        )

    def updatedOwnerShip(self, ownership):
        self.ownership = ownership


class LoanBorrower:
    def __init__(self, cust_id, acc_id, borrower_role="Primary"):
        self.cust_id = cust_id
        self.acc_id = acc_id
        self.borrower_role = borrower_role

    def loanBorrowerMetaData(self):
        print(
            f"\nCustomer ID: {self.cust_id}\n"
            f"Account ID: {self.acc_id}\n"
            f"Borrower Role: {self.borrower_role}"
        )

    def updateBorrowerRole(self, role):
        self.borrower_role = role


# ---------------------------------
# BANK AND BRANCH OBJECTS
# ---------------------------------

bank1 = Bank(
    bank_code="JS0100",
    bank_name="JS Bank",
    head_office_address="Chur Harpal, Rawalpindi"
)

khayaban_branch = Branch(
    branch_code="JS0101",
    branch_name="JS Bank KSS, Rwp",
    branch_location="Awan Market, Khayaban-e-Sir Syed, Rawalpindi",
    bank_code=bank1.bank_code
)

bank1.add_branch(khayaban_branch)
khayaban_branch.branchMetaData()

khayaban_branch.updateBranchAddress("Pindora, Rawalpindi")

print(bank1.search_branch(khayaban_branch))
print(bank1.find_branch_by_name("JS Bank KSS, Rwp"))

bank1.bankMetaData()


# ---------------------------------
# CUSTOMER OBJECTS
# ---------------------------------

cust1 = Customer(
    cust_id="cust0101",
    cust_name="Munira Mistri",
    phone_no="+923451234567",
    address="Sector GHQ, Rawalpindi"
)

cust2 = Customer(
    cust_id="cust0102",
    cust_name="Khazeera Munira",
    phone_no="+923451234567",
    address="Sector GHQ, Rawalpindi"
)

cust1.customerMetaData()
cust2.customerMetaData()


# ---------------------------------
# ACCOUNT OBJECTS
# ---------------------------------

acc1 = Account(
    acc_type="Current",
    acc_id="Acc01",
    acc_balance=500000,
    branch_code=khayaban_branch.branch_code
)

acc2 = Account(
    acc_type="Current",
    acc_id="Acc02",
    acc_balance=580000,
    branch_code=khayaban_branch.branch_code
)

acc1.accountMetaData()
acc2.accountMetaData()


# ---------------------------------
# ACCOUNT TRANSFER
# ---------------------------------

try:
    amount = float(input("Please enter transfer amount: "))
    choice = int(input("Enter 1 for account1 or 2 for account2: "))

    if choice == 1:
        acc1.transactions(acc2, amount)

    elif choice == 2:
        acc2.transactions(acc1, amount)

    else:
        print("Invalid account selection")

except ValueError:
    print("Please enter a valid numeric value")


# ---------------------------------
# ACCOUNT HOLDERS
# ---------------------------------

accHolder1 = AccountHolder(
    cust_id=cust1.cust_id,
    acc_id=acc1.acc_id,
    ownership="Primary"
)

accHolder2 = AccountHolder(
    cust_id=cust2.cust_id,
    acc_id=acc2.acc_id,
    ownership="Joint"
)

accHolder1.accHolderMetaData()
accHolder2.accHolderMetaData()

accHolder1.updatedOwnerShip("Joint")
accHolder2.updatedOwnerShip("Primary")


# ---------------------------------
# LOAN BORROWERS
# ---------------------------------

loanBorrower1 = LoanBorrower(
    cust_id=cust1.cust_id,
    acc_id=acc1.acc_id,
    borrower_role="Primary"
)

loanBorrower2 = LoanBorrower(
    cust_id=cust2.cust_id,
    acc_id=acc2.acc_id,
    borrower_role="Secondary"
)

loanBorrower1.loanBorrowerMetaData()
loanBorrower2.loanBorrowerMetaData()

loanBorrower1.updateBorrowerRole("Secondary")
loanBorrower2.updateBorrowerRole("Primary")


# ---------------------------------
# FINAL ACCOUNT BALANCES
# ---------------------------------

print("\n----- UPDATED ACCOUNT BALANCES -----")

print(f"Account 1: {acc1.get_balance()}")
print(f"Account 2: {acc2.get_balance()}")
