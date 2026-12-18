
from decimal import Decimal
customer_name = "Abhishek Gole" 
account_number = "001234567890"
bank_name = "ABC Bank" 
balance = Decimal("25000.75")
is_active = True 
transaction_count = 15 
account_type = "Savings"
nominee = None 


print("\n========== Bank Account Summary ==========")
print(f"Customer Name      : {customer_name}")
print(f"Account Number     : {account_number}")
print(f"Bank Name          : {bank_name}")
print(f"Balance            : ${balance:.2f}")
print(f"Is Active          : {is_active}")
print(f"Transaction Count  : {transaction_count}")
print(f"Account Type       : {account_type}")
print(f"Nominee            : {nominee}")




print("\n========== Data Type Summary ==========")
print(f"Customer Name      : {type(customer_name)}")
print(f"Account Number     : {type(account_number)}")
print(f"Bank Name          : {type(bank_name)}")
print(f"Balance            : {type(balance)}")
print(f"Is Active          : {type(is_active)}")
print(f"Transaction Count  : {type(transaction_count)}")
print(f"Account Type       : {type(account_type)}")
print(f"Nominee            : {type(nominee)}")

print("==================transaction count into string ======================")
print(f"Transaction Count  : {str(transaction_count)}")
converted_count = str(transaction_count)
print(converted_count)
print(type(converted_count))

print("==================balance into integer ======================")
print(f"Balance            : {int(balance)}")

print("==================Preserve account number leading zeros ======================")
print(f"Account Number     : {account_number}")
print(account_number.zfill(12))