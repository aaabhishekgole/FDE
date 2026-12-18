

merchant_id = "MID10001"
merchant_name = "ABC Enterprises"
transaction_amount = 10000
country = "India"
currency = "INR"
kyc_status = "Approved"
payment_mode = "UPI"
active = True

print(f"Merchant {merchant_name} received {transaction_amount} {currency} through {payment_mode}")

print("\n----- Data Type Validation -----")


print("Merchant ID:", type(merchant_id))
print("Merchant Name:", type(merchant_name))
print("Transaction Amount:", type(transaction_amount))
print("Country:", type(country))
print("Currency:", type(currency))
print("KYC Status:", type(kyc_status))
print("Payment Mode:", type(payment_mode))
print("Active:", type(active))

