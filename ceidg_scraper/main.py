from ceidg_constants import NOTHING_FOUND_MSG, PDF_FILE_NAME
from ceidg_helpers import generate_report_path, cleanup_old_reports
from ceidg_pdf import generate_pdf
from ceidg_postman import send_email
from ceidg_scraper import fetch_ceidg_by_address
from ceidg_dto import Address
import argparse

def main():
    parser = argparse.ArgumentParser(description="Scraper CEIDG -> PDF -> Email")
    parser.add_argument("--city", required=True, help="Miasto (np. Warszawa)")
    parser.add_argument("--street", required=True, help="Ulica (np. Moniuszki)")
    parser.add_argument("--houseNo", required=True, help="Numer budynku (np. 1A)")

    args = parser.parse_args()
    address = Address(city=args.city, street=args.street, house_number=args.houseNo)
    records = fetch_ceidg_by_address(address)

    if records:
        output_pdf_path = generate_report_path(prefix=PDF_FILE_NAME)
        cleanup_old_reports()
        generate_pdf(records, output_pdf_path)
        send_email(output_pdf_path)
    else:
        print(NOTHING_FOUND_MSG.format(address=address))

if __name__ == "__main__":
    main()