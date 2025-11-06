class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease


def search_patients_by_disease(patients, disease):
    return [p.name for p in patients if p.disease.lower() == disease.lower()]


# Example Input
patients = [
    Patient("Alice", 30, "Flu"),
    Patient("Bob", 45, "Diabetes"),
    Patient("Charlie", 35, "Flu")
]

search_disease = "Flu"

# Search operation
matching_patients = search_patients_by_disease(patients, search_disease)

# Output
print(f"Patients with {search_disease}: {matching_patients}")
