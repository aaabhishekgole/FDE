from decimal import Decimal

merchant_name = input("Enter Merchant Name: ")

transaction_amount = Decimal(
    input("Enter Transaction Amount: ")
)

mdr_percentage = Decimal(
    input("Enter MDR Percentage: ")
)

gst_percentage = Decimal(
    input("Enter GST Percentage: ")
)

mdr_amount = transaction_amount * mdr_percentage / 100

gst_amount = mdr_amount * gst_percentage / 100

total_deduction = mdr_amount + gst_amount

settlement_amount = transaction_amount - total_deduction

print("\n========== Settlement Summary ==========")

print(f"Merchant Name      : {merchant_name}")
print(f"Transaction Amount : INR {transaction_amount:,.2f}")
print(f"MDR Amount         : INR {mdr_amount:,.2f}")
print(f"GST Amount         : INR {gst_amount:,.2f}")
print(f"Total Deduction    : INR {total_deduction:,.2f}")
print(f"Settlement Amount  : INR {settlement_amount:,.2f}")

print("========================================")
