FREE_EMAIL_DOMAINS = {"gmail.com", "yahoo.com", "hotmail.com"}


def clean_name(name: str) -> str:
    cleaned = name.strip()
    if not cleaned:
        return "Unknown Company"
    return cleaned.title()


def is_work_email(email: str) -> bool:
    normalized = email.strip().lower()
    if "@" not in normalized:
        return False
    domain = normalized.split("@", 1)[1]
    return domain not in FREE_EMAIL_DOMAINS


def evaluate_lead(company: str, email: str, budget: float) -> bool:
    cleaned_company = clean_name(company)
    valid_work_email = is_work_email(email)

    if valid_work_email and budget >= 2000:
        print(f"QUALIFIED: {cleaned_company} (${budget:,.2f})")
        return True

    if not valid_work_email:
        reason = "free or invalid email domain"
    else:
        reason = "budget below $2,000"

    print(f"REJECTED: {cleaned_company} ({reason})")
    return False


total_leads = 0
qualified_count = 0

while True:
    company = input("\nEnter company name (or 'quit' to finish): ")
    if company.strip().lower() in {"quit", "exit"}:
        break

    email = input("Enter work email: ")
    budget_text = input("Enter budget ($): ")

    try:
        budget = float(budget_text)
    except ValueError:
        print("Invalid budget — please enter a number. Lead skipped.")
        continue

    total_leads += 1
    if evaluate_lead(company, email, budget):
        qualified_count += 1

rejected_count = total_leads - qualified_count
print("\n--- Batch Summary ---")
print(f"Total processed: {total_leads}")
print(f"Qualified:       {qualified_count}")
print(f"Rejected:        {rejected_count}")


