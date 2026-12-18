"""Rule-based merchant onboarding validation using nested IF statements."""


def validate_merchant(kyc_approved, pricing_approved, integration_approved):
    """Return the merchant onboarding result in business-rule order."""
    if kyc_approved:
        if pricing_approved:
            if integration_approved:
                return "Merchant Active"
            return "Integration Approval Pending"
        return "Pricing Approval Pending"
    return "KYC Approval Pending"


if __name__ == "__main__":
    result = validate_merchant(
        kyc_approved=True,
        pricing_approved=True,
        integration_approved=False,
    )
    print("Merchant validation result:", result)

