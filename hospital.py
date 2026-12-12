
patients = []

while True:
 print("\n1. Add Patient")
 print("2. View Patient Records Page by Page")
 print("3. Search Patient")
 print("4. Exit")

choice = input("Enter your choice: ")

if choice == "1":
        print("\n--- Add Patient Record ---")

        patient = {}

        patient["ID"] = input("Enter Patient ID: ")
        patient["Name"] = input("Enter Patient Name: ")
        patient["Age"] = input("Enter Age: ")
        patient["Gender"] = input("Enter Gender: ")
        patient["Disease"] = input("Enter Disease: ")

        patients.append(patient)

        print("\nPatient Added Successfully!")

elif choice == "2":
        if not patients:
            print("No Patient Records Found!")
        else:
            for i, patient in enumerate(patients, start=1):
                print("\n--- Patient Page", i, "---")
                for key, value in patient.items():
                    print(key, ":", value)

                if i < len(patients):
                    input("Press Enter for Next Page...")

elif choice == "3":
        search_id = input("Enter Patient ID: ")
        found = False

        for patient in patients:
            if patient["ID"] == search_id:
                print("Patient Found!")
                print(patient)
                found = True
                break

        if not found:
            print("Patient Not Found!")

elif choice == "4":
        print("Thank You!")


else:
        print("Invalid Choice!")
