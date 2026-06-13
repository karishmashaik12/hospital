from abc import ABC, abstractmethod
class DoctorNotFoundException(Exception):
    pass
class PatientNotFoundException(Exception):
    pass
class AppointmentAlreadyExistsException(Exception):
    pass
class InvalidAgeException(Exception):
    pass
class InvalidFeeException(Exception):
    pass
class BillingException(Exception):
    pass
class Person(ABC):
    def __init__(self, id, name, age, phone):
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
    @abstractmethod
    def display_details(self):
        pass
class Doctor(Person):
    def __init__(self, doctor_id, name, age, phone,
                 specialization, consultation_fee):
        super().__init__(doctor_id, name, age, phone)
        if age <= 0:
            raise InvalidAgeException("Invalid Age")
        if consultation_fee <= 0:
            raise InvalidFeeException("Invalid Fee")
        self.specialization = specialization
        self.__consultation_fee = consultation_fee
    def get_consultation_fee(self):
        return self.__consultation_fee
    def set_consultation_fee(self, fee):
        self.__consultation_fee = fee
    def display_details(self):
        print(f"Doctor ID : {self.id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Specialization : {self.specialization}")
        print(f"Consultation Fee : {self.__consultation_fee}")
class Patient(Person):
    def __init__(self, patient_id, name, age, phone, disease):
        super().__init__(patient_id, name, age, phone)
        if age <= 0:
            raise InvalidAgeException("Invalid Age")
        self.disease = disease
        self.admission_status = "Admitted"
        self.__medical_history = []
    def add_medical_history(self, treatment):
        self.__medical_history.append(treatment)
    def get_medical_history(self):
        return self.__medical_history
    def display_details(self):
        print(f"Patient ID : {self.id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Disease : {self.disease}")
        print(f"Status : {self.admission_status}")
class HospitalManagement:
    def __init__(self):
        self.doctors = {}
        self.patients = {}
        self.appointments = []
        self.diseases = set()
        self.total_revenue = 0
    def add_doctor(self):
        doctor_id = input("Doctor ID: ")
        if doctor_id in self.doctors:
            print("Doctor ID already exists")
            return
        name = input("Name: ")
        age = int(input("Age: "))
        phone = input("Phone: ")
        specialization = input("Specialization: ")
        fee = float(input("Consultation Fee: "))
        doctor = Doctor(
            doctor_id,
            name,
            age,
            phone,
            specialization,
            fee
        )
        self.doctors[doctor_id] = doctor
        print("Doctor Added Successfully")
    def add_patient(self):
        patient_id = input("Patient ID: ")
        if patient_id in self.patients:
            print("Patient ID already exists")
            return
        name = input("Name: ")
        age = int(input("Age: "))
        phone = input("Phone: ")
        disease = input("Disease: ")
        patient = Patient(
            patient_id,
            name,
            age,
            phone,
            disease
        )
        self.patients[patient_id] = patient
        self.diseases.add(disease)
        print("Patient Added Successfully")
    def view_doctors(self):
        for doctor in self.doctors.values():
            doctor.display_details()
            print("-" * 30)
    def view_patients(self):
        for patient in self.patients.values():
            patient.display_details()
            print("-" *30)
    def search_doctor(self):
        doctor_id = input("Enter Doctor ID: ")
        if doctor_id not in self.doctors:
            raise DoctorNotFoundException(
                "Doctor Not Found"
            )
        self.doctors[doctor_id].display_details()
    def search_patient(self):
        patient_id = input("Enter Patient ID: ")
        if patient_id not in self.patients:
            raise PatientNotFoundException(
                "Patient Not Found"
            )
        self.patients[patient_id].display_details()
    def book_appointment(self):
        appointment_id = input("Appointment ID: ")
        doctor_id = input("Doctor ID: ")
        patient_id = input("Patient ID: ")
        date = input("Date: ")
        time = input("Time: ")
        if doctor_id not in self.doctors:
            raise DoctorNotFoundException()
        if patient_id not in self.patients:
            raise PatientNotFoundException()
        for app in self.appointments:
            if app["doctor_id"] == doctor_id and \
               app["date"] == date and \
               app["time"] == time:
                raise AppointmentAlreadyExistsException(
                    "Slot Already Booked"
                )
        self.appointments.append({
            "appointment_id": appointment_id,
            "doctor_id": doctor_id,
            "patient_id": patient_id,
            "date": date,
            "time": time
        })
        print("Appointment Booked Successfully")
    def view_appointments(self):
        for app in self.appointments:
            doctor_name = self.doctors[
                app["doctor_id"]
            ].name
            patient_name = self.patients[
                app["patient_id"]
            ].name
            print(
                app["appointment_id"],
                doctor_name,
                patient_name,
                app["date"],
                app["time"]
        )
    def add_treatment(self):
        patient_id = input("Patient ID: ")
        if patient_id not in self.patients:
            raise PatientNotFoundException()
        treatment = input(
            "Treatment Description: "
        )
        self.patients[patient_id].add_medical_history(
            treatment
        )
        print("Treatment Added")
    def view_treatment_history(self):
        patient_id = input("Patient ID: ")
        if patient_id not in self.patients:
            raise PatientNotFoundException()
        history = self.patients[
            patient_id
        ].get_medical_history()
        for record in history:
            print(record)
    def generate_bill(self):
        patient_id = input("Patient ID: ")
        if patient_id not in self.patients:
            raise PatientNotFoundException()
        consultation_fee = float(
            input("Consultation Fee: ")
        )
        medicine = float(
            input("Medicine Charges: ")
        )
        lab = float(
            input("Lab Charges: ")
        )
        total = consultation_fee + medicine + lab
        self.total_revenue += total
        print("\nBilling Summary")
        print("Consultation Fee :", consultation_fee)
        print("Medicine Charges :", medicine)
        print("Lab Charges :", lab)
        print("Total Bill :", total)
    def discharge_patient(self):
        patient_id = input("Patient ID: ")
        if patient_id not in self.patients:
            raise PatientNotFoundException()
        self.patients[
            patient_id
        ].admission_status = "Discharged"
        print("Patient Discharged Successfully")
    def reports(self):
        print("\n----- REPORT -----")
        print("Total Doctors :", len(self.doctors))
        print("Total Patients :", len(self.patients))
        print("Total Appointments :", len(self.appointments))
        print("Unique Diseases :", self.diseases)
        print("Total Revenue :", self.total_revenue)
hospital = HospitalManagement()
while True:
    print("\n===== HOSPITAL MANAGEMENT =====")
    print("1. Add Doctor")
    print("2. Add Patient")
    print("3. View Doctors")
    print("4. View Patients")
    print("5. Search Doctor")
    print("6. Search Patient")
    print("7. Book Appointment")
    print("8. View Appointments")
    print("9. Add Treatment")
    print("10. View Treatment History")
    print("11. Generate Bill")
    print("12. Discharge Patient")
    print("13. Reports")
    print("14. Exit")
    choice = int(input("Enter Choice: "))
    try:
        if choice == 1:
            hospital.add_doctor()
        elif choice == 2:
            hospital.add_patient()
        elif choice == 3:
            hospital.view_doctors()
        elif choice == 4:
            hospital.view_patients()
        elif choice == 5:
            hospital.search_doctor()
        elif choice == 6:
            hospital.search_patient()
        elif choice == 7:
            hospital.book_appointment()
        elif choice == 8:
            hospital.view_appointments()
        elif choice == 9:
            hospital.add_treatment()
        elif choice == 10:
            hospital.view_treatment_history()
        elif choice == 11:
            hospital.generate_bill()
        elif choice == 12:
            hospital.discharge_patient()
        elif choice == 13:
            hospital.reports()
        elif choice == 14:
            print("Thank You")
            break
        else:
            print("Invalid Choice")
    except Exception as e:
        print("Error:", e)