"""Clean and summarize a small, intentionally messy user dataset."""

# Each line contains a name, email, and age; whitespace/case and some fields are messy.
RAW_DATA = """ Alice , ALICE@Email.com , 24
bob , bob@email.com , 30
CHARLIE, charlie@work.org, 24
 Dana , , 19
Eve, eve@blocked.test, 28
bob, bob@email.com, 30
"""
CONFIG = (100, "Guest", "v1.2")  # Immutable script settings.
BANNED_DOMAINS = {"blocked.test", "spam.example"}


def valid_email(email):
    """Return whether an email has one non-empty local and domain part."""
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return bool(local and domain and "." in domain and not domain.startswith(".") and not domain.endswith("."))


def main():
    print("=== Data Wrangler Analytics Tool ===")

    # Unpack the tuple into named configuration values and use a tuple method.
    max_rows, guest_label, version = CONFIG
    print("\n[Configuration]")
    print(f"Maximum rows: {max_rows}; fallback label: {guest_label}; version: {version}")
    print(f"CONFIG contains {CONFIG.count(guest_label)} fallback label(s).")

    # Split text into rows, then split and normalize each comma-separated field.
    print("\n[String cleaning]")
    rows = [line.strip() for line in RAW_DATA.strip().splitlines()]
    records = []
    for row in rows:
        fields = [field.strip() for field in row.split(",")]
        if len(fields) != 3:
            print(f"Skipped malformed row: {row}")
            continue
        raw_name, raw_email, raw_age = fields
        name = raw_name.title() or guest_label
        email = raw_email.lower()
        try:
            age = int(raw_age)
            if age < 0:
                raise ValueError
        except ValueError:
            print(f"Skipped row with invalid age: {row}")
            continue
        records.append((name, email, age))
        print(f"{raw_name!r} -> {name!r}; email={email or '(missing)'}; age={age}")

    # Lists store cleaned names; built-in append, remove, and sort are demonstrated.
    print("\n[List processing]")
    names = [name for name, _email, _age in records]
    names.append("Zoe")
    if "Zoe" in names:
        names.remove("Zoe")  # Remove a temporary example entry after demonstrating remove().
    names.sort()
    valid_email_names = [name for name, email, _age in records if valid_email(email)]
    print(f"Sorted cleaned names: {names}")
    print(f"Names with valid email addresses: {valid_email_names}")

    # Sets keep unique domains and reveal which records use a banned domain.
    print("\n[Set processing]")
    domains = {email.rsplit("@", 1)[1] for _name, email, _age in records if valid_email(email)}
    banned_used = domains.intersection(BANNED_DOMAINS)
    allowed_domains = domains.difference(BANNED_DOMAINS)
    blocked_users = [name for name, email, _age in records
                     if valid_email(email) and email.rsplit("@", 1)[1] in BANNED_DOMAINS]
    print(f"Unique email domains: {sorted(domains)}")
    print(f"Allowed domains: {sorted(allowed_domains)}")
    print(f"Banned domains found: {sorted(banned_used)}")
    print(f"Users on banned domains: {blocked_users}")

    # A dictionary maps names to ages; a comprehension classifies ages over 25.
    print("\n[Dictionary summary]")
    ages = {name: age for name, email, age in records if valid_email(email)}
    over_25 = {name: age > 25 for name, age in ages.items()}
    for name, is_over_25 in over_25.items():
        label = "over 25" if is_over_25 else "25 or younger"
        print(f"{name}: age {ages[name]} ({label})")

    print(f"\nValid-email records: {len(valid_email_names)} of {len(records)}")
    print(f"Tuple method example: CONFIG.index({guest_label!r}) = {CONFIG.index(guest_label)}")


if __name__ == "__main__":
    main()
