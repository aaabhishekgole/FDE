
from decimal import Decimal

transaction_amount = Decimal("10000")
mdr_percentage = Decimal("2")
gst_percentage = Decimal("18")

mdr_amount = transaction_amount * mdr_percentage / 100

gst_amount = mdr_amount * gst_percentage / 100

total_deduction = mdr_amount + gst_amount

settlement_amount = transaction_amount - total_deduction

print("----- Payment Summary -----")

print("Transaction Amount:", transaction_amount)
print("MDR Amount:", mdr_amount)
print("GST Amount:", gst_amount)
print("Total Deduction:", total_deduction)
print("Settlement Amount:", settlement_amount)