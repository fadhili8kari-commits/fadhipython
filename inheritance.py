class Patient:
    def __init__(self, name, gender, diagnosis, amount_to_pay):
        self.name = name
        self.gender = gender
        self.diagnosis = diagnosis
        self.amount_to_pay = amount_to_pay
class Inpatient(Patient):
    def __init__(self, name, gender, diagnosis, amount_to_pay, days_admitted):
        super().__init__(name, gender, diagnosis, amount_to_pay)
        self.dats_admitted = days_admitted

Patient1 = Patient("James","Male","constipation",5000)
Inpatient1 = Patient("Chelsey","Famale","pneumonia",80000)

