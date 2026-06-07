from pypdf import PdfReader


def view_metadata(pdf_file):
    try:
        reader = PdfReader(pdf_file)
        if reader.is_encrypted:
            password = input("PDF Password: ")
            reader.decrypt(password)

        metadata = reader.metadata

        print("\n=== PDF Metadata ===")

        if metadata:
            print(f"Title: {metadata.get('/Title', 'Not Available')}")
            print(f"Author: {metadata.get('/Author', 'Not Available')}")
            print(f"Creator: {metadata.get('/Creator', 'Not Available')}")
            print(f"Producer: {metadata.get('/Producer', 'Not Available')}")
            print(f"Creation Date: {metadata.get('/CreationDate', 'Not Available')}")
            print(f"Modification Date: {metadata.get('/ModDate', 'Not Available')}")
        else:
            print("No metadata found.")

    except Exception as error:
        print(f"Error: {error}")