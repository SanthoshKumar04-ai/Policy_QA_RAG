# tools/create_mock_pdfs.py
from fpdf import FPDF
import os

texts = {
    "sample_health_policy.pdf": "HEALTH INSURANCE POLICY\n\nPolicy Name: Health Secure Plan\nMaximum Sum Insured: Rs.5,00,000\nCoverage: Hospitalization, Pre and Post Hospitalization (30/60 days), Day Care procedures.\nExclusions: Cosmetic treatments, pre-existing diseases during waiting period.\nClaim Process:\n1. Inform the insurer within 24 hours.\n2. Submit claim form and discharge summary.\n3. Payment will be processed within 15 working days.\n\nWaiting Period: 48 months for pre-existing diseases.",
    "sample_vehicle_policy.pdf": "VEHICLE INSURANCE POLICY\n\nPolicy Name: Drive Safe Plan\nInsured Declared Value (IDV): Rs.8,00,000\nCoverage: Accidental damage, Theft, Natural calamities, Third party liability.\nExclusions: Drunk driving, intentional damage.\nClaim Process:\n1. File FIR for theft/accident.\n2. Intimate insurer within 24 hours.\n3. Inspection and claim settlement within 7 working days.\n\nAdd-ons: Zero depreciation, Roadside assistance."
}

os.makedirs("data/policies", exist_ok=True)

for filename, content in texts.items():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for line in content.split("\n"):
        pdf.multi_cell(0, 10, line)
    pdf.output(f"data/policies/{filename}")

print("✅ Mock policy PDFs created in data/policies/")
