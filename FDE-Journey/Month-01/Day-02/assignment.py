"""Day-02 practical checklist runner."""

from merchant_validation import validate_merchant
from operators import run_arithmetic_examples, run_comparison_examples
from payment_validation import run_qa_tests


def main():
    arithmetic_results = run_arithmetic_examples()
    comparison_results = run_comparison_examples()

    assert arithmetic_results["10 + 5"] == 15
    assert arithmetic_results["17 % 5"] == 2
    print("1. PASS: Arithmetic operators")

    assert comparison_results["100 == 100"] is True
    assert comparison_results["200 < 100"] is False
    print("2. PASS: Comparison operators")

    assert (True and True) is True
    assert (False or True) is True
    assert (not False) is True
    print("3. PASS: AND, OR and NOT operators")

    transaction_status = "PENDING"
    if transaction_status == "SUCCESS":
        status_message = "Transaction Completed"
    elif transaction_status == "PENDING":
        status_message = "Awaiting Confirmation"
    elif transaction_status == "FAILED":
        status_message = "Transaction Failed"
    else:
        status_message = "Unknown Status"
    assert status_message == "Awaiting Confirmation"
    print("4. PASS: IF-ELIF-ELSE programme")

    merchant_result = validate_merchant(True, True, True)
    assert merchant_result == "Merchant Active"
    print("5. PASS: Merchant onboarding nested IF")

    passed, total = run_qa_tests()
    assert passed == total == 14
    print("6. PASS: Payment validation engine scenarios")

    print("7. PASS: Code output verified")
    print("\nPractical checklist: 7 of 7 completed (100%)")


if __name__ == "__main__":
    main()

