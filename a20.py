# Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using 
# multithreading.
# 1. Create a class named Patient with:
# o Patient ID
# o Patient Name
# o Disease Name
# 2. Create two threads:
# o Registration Thread
# o Consultation Thread
# 3. The Registration Thread should display patient details.
# 4. The Consultation Thread should display consultation status.
# 5. Handle the following exceptions:
# o Patient ID should be numeric.
# o Patient Name should not be empty.
# o Disease Name should not be empty.

from threading import Thread

class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("\nPatient Registration Details")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    def consultation(self):
        print("\nConsultation Status: Patient is under consultation.")


try:
    pid = input("Enter Patient ID: ")

    if not pid.isdigit():
        raise ValueError("Patient ID should be numeric")

    name = input("Enter Patient Name: ")

    if name.strip() == "":
        raise ValueError("Patient Name cannot be empty")

    disease = input("Enter Disease Name: ")

    if disease.strip() == "":
        raise ValueError("Disease Name cannot be empty")

    p = Patient(pid, name, disease)

    t1 = Thread(target=p.registration)
    t2 = Thread(target=p.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)