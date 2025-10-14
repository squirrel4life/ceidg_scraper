# ceidg_scraper

## 🇵🇱 Opis projektu
**ceidg_scraper** to skrypt w **Pythonie**, który automatyzuje proces wyszukiwania firm w publicznej bazie **CEIDG** (Centralna Ewidencja i Informacja o Działalności Gospodarczej) na podstawie **adresu**.  
Dzięki wykorzystaniu **Selenium**, skrypt sam otwiera stronę CEIDG, wypełnia pola wyszukiwania, pobiera wyniki i generuje raport w formacie **PDF**, który następnie wysyła na wskazany adres e-mail.

Projekt ma charakter edukacyjny i pokazuje praktyczne użycie **automatyzacji przeglądarki**, **web scrapingu**, **generowania raportów** i **obsługi maili** w Pythonie.

---

## 🇵🇱 Funkcjonalności
- Automatyczne wyszukiwanie firm **po adresie** w bazie CEIDG przy użyciu Selenium  
- Generowanie raportu wyników w formacie **PDF**  
- Wysyłka raportu PDF na adres e-mail odbiorcy  
- Obsługa konfiguracji przez plik `.env`  
- Logowanie przebiegu i błędów w konsoli  

---

## 🇵🇱 Technologie
- **Python 3.10+**
- **Selenium**
- **FPDF2**
- **smtplib**
- **python-dotenv**

---

## 🇵🇱 Wymagania
- Zainstalowany **Google Chrome** lub inna przeglądarka kompatybilna z Selenium  
- **ChromeDriver** (dopasowany do wersji Twojej przeglądarki)  
- Konto e-mail z możliwością wysyłania wiadomości przez **SMTP**  
- Python 3.10+

---

## 🇵🇱 Konfiguracja pliku `.env`
Przed uruchomieniem skryptu utwórz plik `.env` w głównym katalogu projektu i uzupełnij go swoimi danymi SMTP:

```
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password
EMAIL_TO=recipient_email@gmail.com
```

> 🔒 *Uwaga:* hasło aplikacji (app password) można wygenerować w ustawieniach konta e-mail (np. Gmail → Bezpieczeństwo → Hasła aplikacji).

---

## 🇵🇱 Uruchomienie
1. Sklonuj repozytorium:  
   ```bash
   git clone https://github.com/squirrel4life/ceidg_scraper.git
   cd ceidg_scraper
   ```
2. Zainstaluj wymagane biblioteki:  
   ```bash
   pip install selenium fpdf2 python-dotenv
   ```
3. Upewnij się, że plik `chromedriver` jest dostępny w Twojej ścieżce (PATH).  
4. Utwórz plik `.env` zgodnie z [przykładem powyżej](#-konfiguracja-pliku-env).  
5. Uruchom skrypt zgodnie z [przykładem poniżej](#-przykład-działania).
6. Po zakończeniu działania:
   - raport PDF (np. `Sprawozdanie_CEIDG.pdf`) zostanie zapisany lokalnie,  
   - a następnie wysłany e-mailem do odbiorcy zdefiniowanego w `.env`.

---

## 🇵🇱 Przykład działania
Wejście (adres do wyszukania):  
```
py main.py --city Warszawa --street Moniuszki --houseNo 1A
```
Działanie:
- Selenium otwiera stronę CEIDG, wypełnia formularz i pobiera dane firm.  
- Dane zostają zapisane w raporcie PDF.  
- Raport zostaje wysłany e-mailem do odbiorcy.  

Wynik:  
📄 `Sprawozdanie_CEIDG.pdf` zawiera listę firm zarejestrowanych pod wskazanym adresem.

---

# ceidg_scraper

## 🇬🇧 Project description
**ceidg_scraper** is a **Python** script that automates searching for companies in Poland's public **CEIDG** (Central Registration and Information on Business) database by **address**.  
Using **Selenium**, the script automatically opens the CEIDG website, fills in the search fields, retrieves results, and generates a **PDF report**, which it then sends to a specified email address.

This project demonstrates practical use of **browser automation**, **web scraping**, **PDF generation**, and **email handling** in Python.

---

## 🇬🇧 Features
- Automated company search **by address** using Selenium  
- Generates **PDF report** with results  
- Sends PDF report via email  
- Configuration through `.env` file  
- Console logging for progress and errors  

---

## 🇬🇧 Tech stack
- **Python 3.10+**
- **Selenium**
- **FPDF2**
- **smtplib**
- **python-dotenv**

---

## 🇬🇧 Requirements
- Installed **Google Chrome** (or another Selenium-compatible browser)  
- **ChromeDriver** matching your browser version  
- Email account capable of sending mail via **SMTP**  
- Python 3.10+

---

## 🇬🇧 Environment configuration (.env)
Before running, create a `.env` file in the project root directory and fill it with your SMTP credentials:

```
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password
EMAIL_TO=recipient_email@gmail.com
```

> 🔒 *Note:* You must generate an **app password** in your email account (e.g., Gmail → Security → App passwords).

---

## 🇬🇧 How to run
1. Clone the repository:  
   ```bash
   git clone https://github.com/squirrel4life/ceidg_scraper.git
   cd ceidg_scraper
   ```
2. Install dependencies:  
   ```bash
   pip install selenium fpdf2 python-dotenv
   ```
3. Ensure `chromedriver` is available in your PATH.  
4. Create a `.env` file as shown [above](#-environment-configuration-env).  
5. Run the script as shown [below](#-example-usage).
6. After execution:
   - the PDF report (e.g., `Sprawozdanie_CEIDG.pdf`) will be saved locally,  
   - and automatically sent to the recipient specified in `.env`.

---

## 🇬🇧 Example usage
Input (address):  
```
py main.py --city Warszawa --street Moniuszki --houseNo 1A
```
Process:
- Selenium opens the CEIDG website, fills in the form, and retrieves company data.  
- A PDF report is generated with the results.  
- The report is sent via email.

Output:  
📄 `Sprawozdanie_CEIDG.pdf` containing a list of companies registered at the provided address.
