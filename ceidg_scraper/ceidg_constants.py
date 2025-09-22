SEARCH_URL = "https://aplikacja.ceidg.gov.pl/CEIDG/CEIDG.Public.UI/Search.aspx"
AWAIT_ELEMENT_TIMEOUT = 10
CITY_INPUT_ID = "MainContentForm_txtCity"
STREET_INPUT_ID = "MainContentForm_txtStreet"
HOUSE_NUMBER_INPUT_ID = "MainContentForm_txtEstateNumber"
ADDRESS_TYPE_SELECT_ID = "MainContentForm_ddlAddressType"
SEARCH_BUTTON_ID = "MainContentForm_btnInputSearch"
NIP_LABEL_ID = "MainContentForm_lblNip"
STATUS_LABEL_ID = "MainContentForm_lblStatus"
FIRST_NAME_LABEL_ID = "MainContentForm_lblFirstName"
LAST_NAME_LABEL_ID = "MainContentForm_lblLastName"
CITIZENSHIP_LABEL_ID = "MainContentForm_lblCitizenship"
COMPANY_NAME_LABEL_ID = "MainContentForm_lblName"
REGON_LABEL_ID = "MainContentForm_lblRegon"
DETAILS_BUTTONS_SELECTOR = "#MainContentForm_DataListEntities tbody tr td article div a"
SUSPENDED_STATUS = "Zawieszony"
DEFAULT_EMAIL_SUBJECT = "Dane z CEIDG od Misia"
NOTHING_FOUND_MSG = "Nie znaleziono podmiotów prawnych zarejestrowanych pod adresem {address}"
PDF_FILE_NAME = "Sprawozdanie_CEIDG"
SENDER_FRIENDLY_NAME = "Zakochany Miś"
RECIPIENTS_FRIENDLY_NAME = "Wiewióreczki"
RECIPIENTS_TECH_ADDRESS = "squirrels@love.bear"
ADDRESS_TYPE_OPTIONS = [
    "Adres głównego miejsca prowadzenia działalności",
    "Adres dodatkowego miejsca prowadzenia działalności",
    "Adres do doręczeń"
]
POLISH_MONTHS = [
    "stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
    "lipca", "sierpnia", "września", "października", "listopada", "grudnia"
]
DEFAULT_EMAIL_MESSAGE = """
Szanowni Państwo,

W załączniku przesyłamy dane z CEIDG w formacie PDF.

Z poważaniem,
Zespół CEIDG Scraper
"""