# Logical Operators

# AND: Both conditions must be True
merchant_active = True
kyc_approved = True
print(merchant_active and kyc_approved)  # Output: True

# OR: At least one condition must be True
pan_verified = False
aadhaar_verified = True
print(pan_verified or aadhaar_verified)  # Output: True

# NOT: Reverses the Boolean result
merchant_blocked = True
print(not merchant_blocked)  # Output: False
