from pypdf import PdfReader


def generate_security_report(pdf_file, password_strength, pdf_password):
    try:
        reader = PdfReader(pdf_file)
        if reader.is_encrypted:     
            reader.decrypt(pdf_password)
        encrypted = "Yes" if reader.is_encrypted else "No"

        metadata = reader.metadata
        metadata_present = "Yes" if metadata else "No"

        score = 0

        if encrypted == "Yes":
            score += 40

        if metadata_present == "Yes":
            score += 20

        if password_strength.lower() == "strong":
            score += 40
        elif password_strength.lower() == "medium":
            score += 25
        else:
            score += 10

        if score >= 80:
            status = "Secure PDF"
        elif score >= 50:
            status = "Moderate Security"
        else:
            status = "Needs Improvement"

        print("\n=== Security Report ===")
        print(f"Encrypted: {encrypted}")
        print(f"Metadata Present: {metadata_present}")
        print(f"Password Strength: {password_strength}")
        print(f"Security Score: {score}/100")
        print(f"Status: {status}")

    except Exception:
        print("\n❌ Access Denied")
        print("Incorrect PDF Password")