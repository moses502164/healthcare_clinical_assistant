from backend.database.connection import Base, engine, SessionLocal
from backend.models.patient import Patient
from backend.models.visit import Visit
from backend.models.prescription import Prescription
from backend.models.insurance import InsurancePlan


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    db.query(Patient).delete()
    db.query(Visit).delete()
    db.query(Prescription).delete()
    db.query(InsurancePlan).delete()

    db.add_all([
        Patient(patient_id="P001", name="Ahamed Jasir"),
        Patient(patient_id="P002", name="Ananya Sharma"),
        Patient(patient_id="P003", name="Rahul Das"),
    ])

    db.add_all([
        Visit(patient_id="P001", visit_date="2026-01-20", notes="Patient had fever and cough. Vitals stable."),
        Visit(patient_id="P002", visit_date="2026-01-25", notes="Patient reported headache and mild fatigue."),
        Visit(patient_id="P003", visit_date="2026-01-28", notes="Patient visited for routine check-up. No major complaints."),
    ])

    db.add_all([
        Prescription(patient_id="P001", visit_date="2026-01-20", medication="Paracetamol", dosage="500mg", duration_days=3),
        Prescription(patient_id="P001", visit_date="2026-01-20", medication="Cetirizine", dosage="10mg", duration_days=5),

        Prescription(patient_id="P002", visit_date="2026-01-25", medication="Paracetamol", dosage="500mg", duration_days=2),

        Prescription(patient_id="P003", visit_date="2026-01-28", medication="Vitamin D", dosage="60000 IU", duration_days=30),
    ])

    db.add_all([
        InsurancePlan(
            provider="MediSure",
            plan_name="Silver Plan",
            coverage_rules="Covers OPD visits. Covers generic medicines. Max OPD claim 5000 per year."
        ),
        InsurancePlan(
            provider="HealthPlus",
            plan_name="Gold Plan",
            coverage_rules="Covers OPD + diagnostics. Pre-authorization required for advanced imaging."
        )
    ])

    db.commit()
    db.close()

    print("✅ Database seeded successfully with updated patient name")


if __name__ == "__main__":
    seed()
