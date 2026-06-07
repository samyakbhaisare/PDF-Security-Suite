from pdf_encryptor import encrypt_pdf
from password_checker import check_password_strength
from metadata_viewer import view_metadata
from security_report import generate_security_report


while True:
    print("\n=== PDF Security Suite ===")
    print("1. Protect PDF")
    print("2. View Metadata")
    print("3. Generate Security Report")
    print("4. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        pdf_file = input("Enter PDF Path: ")
        password = input("Enter Password: ")

        strength = check_password_strength(password)

        if strength == "Weak":
            print("\n❌ Encryption Blocked")
            print("\nWeak password detected.")
            print("Try: Secure@123")
            continue

        print(f"\nPassword Strength: {strength}")

        output_file = "protected.pdf"
        encrypt_pdf(pdf_file, output_file, password)

    elif choice == "2":
        pdf_file = input("Enter PDF Path: ")
        view_metadata(pdf_file)

    elif choice == "3":
        pdf_file = input("Enter PDF Path: ")
        password = input("Enter Password Used For PDF: ")

        strength = check_password_strength(password)

        generate_security_report(pdf_file, strength, password)

    elif choice == "4":
        print("\nExiting PDF Security Suite...")
        break

    else:
        print("\nInvalid Choice.")