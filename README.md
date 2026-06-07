# PDF Security Suite

A Python-based PDF security tool that helps users protect PDF files using password encryption, analyze password strength, inspect PDF metadata, and generate security reports.

---

## Features

- PDF Password Protection
- Password Strength Analysis
- Weak Password Blocking
- PDF Metadata Viewer
- Security Report Generation
- Menu-Driven Command Line Interface (CLI)

---

## Technologies Used

- Python 3
- pypdf
- File Handling
- Command Line Interface (CLI)

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/samyakbhaisare/PDF-Security-Suite.git
```

### 2. Navigate to Project Directory

```bash
cd PDF-Security-Suite
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application:

```bash
python main.py
```

### Main Menu

```text
=== PDF Security Suite ===

1. Protect PDF
2. View Metadata
3. Generate Security Report
4. Exit
```

---

## Example Outputs

### Weak Password Detection

```text
=== Password Analysis ===

Length: 5
Uppercase: No
Lowercase: Yes
Digits: Yes
Special Characters: No
Strength: Weak

❌ Encryption Blocked

Weak password detected.
Try: Secure@123
```

### Strong Password Encryption

```text
=== Password Analysis ===

Length: 10
Uppercase: Yes
Lowercase: Yes
Digits: Yes
Special Characters: Yes
Strength: Strong

Password Strength: Strong

[+] Protected PDF saved as: protected.pdf
```

### Security Report

```text
=== Security Report ===

Encrypted: Yes
Metadata Present: Yes
Password Strength: Strong
Security Score: 100/100
Status: Secure PDF
```

---

## Screenshots

### Weak Password Detection

![Weak Password Detection](screenshots/01_weak_password_blocked.png)

### PDF Protection Output

![PDF Protection Output](screenshots/02_pdf_protected.png)

### Security Report Output

![Security Report Output](screenshots/03_security_report.png)

---

## Project Structure

```text
PDF-Security-Suite/
│
├── main.py
├── pdf_encryptor.py
├── password_checker.py
├── metadata_viewer.py
├── security_report.py
├── requirements.txt
├── README.md
├── PDF_Security_Suite_Report.pdf
├── test_pdf.pdf
│
└── screenshots/
    ├── 01_weak_password_blocked.png
    ├── 02_pdf_protected.png
    └── 03_security_report.png
```

---

## Applications

- PDF Document Protection
- Personal Document Security
- Educational Cybersecurity Projects
- Security Awareness Demonstrations
- Learning PDF Encryption Concepts

---

## Ethical Use

This tool should only be used on PDF files owned by the user or on files for which authorization has been granted.

---

## Author

**Samyak Bhaisare**

---

## License

This project is developed for educational and learning purposes.