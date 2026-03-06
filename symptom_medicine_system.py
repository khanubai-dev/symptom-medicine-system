symptom = input("Enter symptom: ")

# Suggest medicine based on symptom
if symptom.lower() == "fever":
    print("Suggested medicine: Paracetamol")
elif symptom.lower() == "cough":
    print("Suggested medicine: Cough Syrup")
elif symptom.lower() == "infection":
    print("Suggested medicine: Antibiotics")
else:
    print("Consult a doctor")
