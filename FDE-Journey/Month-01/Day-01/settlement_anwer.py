transaction_amount = 50_000
mdr_rate = 0.015
gst_rate = 0.18

mdr_amount = transaction_amount * mdr_rate
gst_amount = mdr_amount * gst_rate
total_deduction = mdr_amount + gst_amount
net_settlement = transaction_amount - total_deduction

print(f"A. MDR Amount: ₹{mdr_amount:,.2f}")
print(f"B. GST Amount: ₹{gst_amount:,.2f}")
print(f"C. Total Deduction: ₹{total_deduction:,.2f}")
print(f"D. Net Settlement: ₹{net_settlement:,.2f}")
