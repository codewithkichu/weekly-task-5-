# Online Payment System using Polymorphism


class Payment:
    def pay(self, amount):
        print("Processing payment of ₹", amount)



class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"\nPaid ₹{amount} using Credit Card.")
        print("Verifying card details...")
        print("Transaction successful!")



class UPIPayment(Payment):
    def pay(self, amount):
        print(f"\nPaid ₹{amount} using UPI.")
        print("Redirecting to UPI app...")
        print("Transaction successful!")



class WalletPayment(Payment):
    def pay(self, amount):
        print(f"\nPaid ₹{amount} using Wallet.")
        print("Checking wallet balance...")
        print("Transaction successful!")



print("===== Online Payment System =====")
print("1. Credit Card")
print("2. UPI")
print("3. Wallet")

choice = int(input("Select Payment Method (1/2/3): "))
amount = float(input("Enter amount to pay: ₹"))

if choice == 1:
    payment = CreditCardPayment()
elif choice == 2:
    payment = UPIPayment()
elif choice == 3:
    payment = WalletPayment()
else:
    print("Invalid Choice!")
    exit()

payment.pay(amount)