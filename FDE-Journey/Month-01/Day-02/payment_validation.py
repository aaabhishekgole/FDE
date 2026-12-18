"""Rule-based payment validation engine and its QA test scenarios."""

import sys
from decimal import Decimal


SUPPORTED_AMOUNT_TYPES = (int, float, Decimal)
PENDING_BUSINESS_RULES = [
    "Duplicate transaction processing",
    "Unsupported currency validation",
]


def validate_payment(
    merchant_active,
    kyc_approved,
    amount,
    transaction_limit,
    available_balance,
):
    """Validate a payment and return (result, remaining_balance)."""
    if not merchant_active:
        result = "Rejected: Merchant Inactive"
    elif not kyc_approved:
        result = "Rejected: KYC Pending"
    elif isinstance(amount, bool) or not isinstance(amount, SUPPORTED_AMOUNT_TYPES):
        result = "Rejected: Invalid Amount"
    elif amount <= 0:
        result = "Rejected: Invalid Amount"
    elif amount > transaction_limit:
        result = "Rejected: Transaction Limit Exceeded"
    elif amount > available_balance:
        result = "Rejected: Insufficient Balance"
    else:
        result = "Transaction Approved"
        available_balance -= amount

    return result, available_balance


def run_demo():
    """Run the example provided in the Day-02 lesson."""
    result, remaining_balance = validate_payment(
        merchant_active=True,
        kyc_approved=True,
        amount=15000,
        transaction_limit=50000,
        available_balance=25000,
    )

    print(result)
    if result == "Transaction Approved":
        print("Remaining Balance:", remaining_balance)


def get_test_cases():
    """Return the nine business scenarios from the QA coverage table."""
    return [
        ("TC-01", "All conditions valid", True, True, 15000, 50000, 25000,
         "Transaction Approved", 10000),
        ("TC-02", "Merchant inactive", False, True, 15000, 50000, 25000,
         "Rejected: Merchant Inactive", 25000),
        ("TC-03", "KYC not approved", True, False, 15000, 50000, 25000,
         "Rejected: KYC Pending", 25000),
        ("TC-04", "Amount zero", True, True, 0, 50000, 25000,
         "Rejected: Invalid Amount", 25000),
        ("TC-05", "Negative amount", True, True, -100, 50000, 25000,
         "Rejected: Invalid Amount", 25000),
        ("TC-06", "Amount exceeds limit", True, True, 50001, 50000, 100000,
         "Rejected: Transaction Limit Exceeded", 100000),
        ("TC-07", "Amount exceeds balance but is within limit", True, True,
         30000, 50000, 25000, "Rejected: Insufficient Balance", 25000),
        ("TC-08", "Amount equals limit with sufficient balance", True, True,
         50000, 50000, 60000, "Transaction Approved", 10000),
        ("TC-09", "Amount equals balance and is within limit", True, True,
         25000, 50000, 25000, "Transaction Approved", 0),
        ("TC-10", "INR 50,001 also exceeds available balance", True, True,
         50001, 50000, 25000, "Rejected: Transaction Limit Exceeded", 25000),
        ("TC-11", "Merchant inactive and KYC pending", False, False,
         15000, 50000, 25000, "Rejected: Merchant Inactive", 25000),
        ("TC-12", "Amount supplied as a string", True, True,
         "15000", 50000, 25000, "Rejected: Invalid Amount", 25000),
        ("TC-13", "Amount supplied as None", True, True,
         None, 50000, 25000, "Rejected: Invalid Amount", 25000),
        ("TC-14", "Decimal transaction amount", True, True,
         Decimal("15000.50"), Decimal("50000.00"), Decimal("25000.00"),
         "Transaction Approved", Decimal("9999.50")),
    ]


def run_qa_tests():
    """Execute and assert all payment validation scenarios."""
    test_cases = get_test_cases()

    print("\nQA test coverage")
    print("-" * 100)
    print(f"{'TC ID':<7} {'Test scenario':<47} {'Result':<38} {'Status'}")
    print("-" * 100)

    for test_case in test_cases:
        (
            tc_id,
            scenario,
            merchant_active,
            kyc_approved,
            amount,
            transaction_limit,
            available_balance,
            expected_result,
            expected_balance,
        ) = test_case

        actual_result, actual_balance = validate_payment(
            merchant_active,
            kyc_approved,
            amount,
            transaction_limit,
            available_balance,
        )

        passed = (
            actual_result == expected_result
            and actual_balance == expected_balance
        )
        print(
            f"{tc_id:<7} {scenario:<47} {actual_result:<38} "
            f"{'PASS' if passed else 'FAIL'}"
        )
        assert passed, (
            f"{tc_id} failed: expected ({expected_result}, {expected_balance}), "
            f"received ({actual_result}, {actual_balance})"
        )

    print("-" * 100)
    print(f"{len(test_cases)} of {len(test_cases)} payment scenarios passed")
    print("\nPending business requirements:")
    for scenario in PENDING_BUSINESS_RULES:
        print(f"- {scenario}")
    return len(test_cases), len(test_cases)


def read_boolean(prompt):
    """Read a yes/no value for the interactive sandbox."""
    while True:
        value = input(f"{prompt} (yes/no): ").strip().lower()
        if value in {"yes", "y", "true", "1"}:
            return True
        if value in {"no", "n", "false", "0"}:
            return False
        print("Please enter yes or no.")


def read_integer(prompt):
    """Read an integer value for the interactive sandbox."""
    while True:
        try:
            return int(input(f"{prompt}: ").strip())
        except ValueError:
            print("Please enter a valid whole number.")


def run_interactive_sandbox():
    """Collect test data from the user and display the validation result."""
    print("Payment validation sandbox")
    merchant_active = read_boolean("Merchant active")
    kyc_approved = read_boolean("KYC approved")
    amount = read_integer("Transaction amount (INR)")
    transaction_limit = read_integer("Maximum transaction limit (INR)")
    available_balance = read_integer("Available balance (INR)")

    result, remaining_balance = validate_payment(
        merchant_active,
        kyc_approved,
        amount,
        transaction_limit,
        available_balance,
    )

    print("\nValidation result")
    print(result)
    if result == "Transaction Approved":
        print(f"Remaining balance: INR {remaining_balance:,}")


if __name__ == "__main__":
    if "--interactive" in sys.argv:
        run_interactive_sandbox()
    else:
        run_demo()
        run_qa_tests()

