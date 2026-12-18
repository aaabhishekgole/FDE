# Conditional Statements — If, Elif, Else

# 6.1 IF statement
amount = 5000
if amount > 0:
    print("Valid Amount")


# 6.2 IF-ELSE statement
balance = 10000
withdrawal = 12000
if withdrawal <= balance:
    print("Payout Allowed")
else:
    print("Insufficient Balance")


# 6.3 IF-ELIF-ELSE statement
status = "PENDING"
if status == "SUCCESS":
    print("Transaction Completed")
elif status == "PENDING":
    print("Awaiting Confirmation")
elif status == "FAILED":
    print("Transaction Failed")
else:
    print("Unknown Status")


# 7. Nested IF
kyc_approved = True
pricing_approved = True
integration_approved = False

if kyc_approved:
    if pricing_approved:
        if integration_approved:
            print("Merchant Active")
        else:
            print("Integration Approval Pending")
    else:
        print("Pricing Approval Pending")
else:
    print("KYC Approval Pending")
