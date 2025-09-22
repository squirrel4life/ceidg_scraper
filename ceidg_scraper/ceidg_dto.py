class HumanData():
    def __init__(self, first_name, last_name, nationality):
        self.first_name = first_name
        self.last_name = last_name
        self.nationality = nationality

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.nationality})"

class CompanyData:
    def __init__(self, company_name, nip, regon):
        self.company_name = company_name
        self.nip = nip
        self.regon = regon

class BusinessRecord:
    def __init__(self, human_data, company_data, business_area):
        self.human_data = human_data
        self.company_data = company_data
        self.business_area = business_area

class Address:
    def __init__(self, city=None, street=None, house_number=None):
        self.city = city
        self.street = street
        self.house_number = house_number

    def __str__(self):
        return f"ul. {self.street} {self.house_number}, {self.city}"