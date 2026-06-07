from pypdf import PdfReader, PdfWriter


def encrypt_pdf(input_file, output_file, password):
    try:
        reader = PdfReader(input_file)
        writer = PdfWriter()

        for page in reader.pages:
            writer.add_page(page)
        writer.add_metadata(reader.metadata)
        writer.encrypt(password)

        with open(output_file, "wb") as file:
            writer.write(file)

        print(f"[+] Protected PDF saved as: {output_file}")

    except FileNotFoundError:
        print("[-] PDF file not found.")

    except Exception as error:
        print(f"[-] Error: {error}")