from decimal import Decimal

transaction_amount = Decimal("25000")
mdr_percentage = Decimal("1.75")
gst_percentage = Decimal("18")

mdr_amount = transaction_amount * mdr_percentage / 100

gst_amount = mdr_amount * gst_percentage / 100

total_deduction = mdr_amount + gst_amount

settlement_amount = transaction_amount - total_deduction
print(f"0.1 + 0.2 = {Decimal('0.1') + Decimal('0.2'):.2f}")

print("\n========== Settlement Summary ==========")

print(f"Transaction Amount : INR {transaction_amount:,.2f}")
print(f"MDR Amount         : INR {mdr_amount:,.2f}")
print(f"GST Amount         : INR {gst_amount:,.2f}")
print(f"Total Deduction    : INR {total_deduction:,.2f}")
print(f"Settlement Amount  : INR {settlement_amount:,.2f}")

print("========================================")