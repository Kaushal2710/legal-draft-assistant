"""
Script to generate sample legal document templates.
Run this to create example .docx templates with placeholders.
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os


def create_nda_template():
    """Create a sample NDA template with placeholders."""
    doc = Document()
    
    # Title
    title = doc.add_heading('NON-DISCLOSURE AGREEMENT', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Agreement text
    doc.add_paragraph(
        f"This Non-Disclosure Agreement (\"Agreement\") is entered into as of {{{{EffectiveDate}}}}, "
        f"by and between <<CompanyName>> (\"Disclosing Party\"), a corporation organized under the laws of [STATE], "
        f"with its principal place of business at <<CompanyAddress>>, and <<RecipientName>> (\"Receiving Party\"), "
        f"residing at <<RecipientAddress>>."
    )
    
    doc.add_paragraph()
    
    # Recitals
    doc.add_heading('RECITALS', 1)
    doc.add_paragraph(
        f"WHEREAS, the Disclosing Party possesses certain confidential and proprietary information relating to "
        f"<<ProjectDescription>>; and"
    )
    doc.add_paragraph(
        f"WHEREAS, the Receiving Party desires to receive such confidential information for the purpose of "
        f"<<Purpose>>."
    )
    
    doc.add_paragraph()
    
    # Terms
    doc.add_heading('1. DEFINITION OF CONFIDENTIAL INFORMATION', 1)
    doc.add_paragraph(
        f"\"Confidential Information\" means any and all information disclosed by the Disclosing Party to the "
        f"Receiving Party, including but not limited to: technical data, trade secrets, know-how, research, "
        f"product plans, products, services, customers, customer lists, markets, software, developments, "
        f"inventions, processes, formulas, technology, designs, drawings, engineering, hardware configuration "
        f"information, marketing, finances, or other business information."
    )
    
    doc.add_heading('2. OBLIGATIONS OF RECEIVING PARTY', 1)
    doc.add_paragraph(
        f"The Receiving Party agrees to:"
    )
    para = doc.add_paragraph(
        f"(a) Hold and maintain the Confidential Information in strict confidence;",
        style='List Bullet'
    )
    doc.add_paragraph(
        f"(b) Not disclose the Confidential Information to any third parties without prior written consent;",
        style='List Bullet'
    )
    doc.add_paragraph(
        f"(c) Use the Confidential Information solely for the purpose of {{{{Purpose}}}};",
        style='List Bullet'
    )
    doc.add_paragraph(
        f"(d) Protect the Confidential Information with the same degree of care used to protect its own confidential information.",
        style='List Bullet'
    )
    
    doc.add_heading('3. TERM', 1)
    doc.add_paragraph(
        f"This Agreement shall remain in effect for a period of <<TermYears>> years from the Effective Date, "
        f"unless earlier terminated by either party with {{{{NoticeDays}}}} days written notice."
    )
    
    doc.add_heading('4. GOVERNING LAW', 1)
    doc.add_paragraph(
        f"This Agreement shall be governed by and construed in accordance with the laws of the State of [GOVERNING_STATE], "
        f"without regard to its conflict of laws principles."
    )
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Signature section
    doc.add_heading('SIGNATURES', 1)
    doc.add_paragraph()
    
    # Disclosing Party
    doc.add_paragraph("DISCLOSING PARTY:")
    doc.add_paragraph(f"<<CompanyName>>")
    doc.add_paragraph()
    doc.add_paragraph(f"By: _________________________")
    doc.add_paragraph(f"Name: <<SignatoryName>>")
    doc.add_paragraph(f"Title: <<SignatoryTitle>>")
    doc.add_paragraph(f"Date: _________________________")
    
    doc.add_paragraph()
    
    # Receiving Party
    doc.add_paragraph("RECEIVING PARTY:")
    doc.add_paragraph(f"<<RecipientName>>")
    doc.add_paragraph()
    doc.add_paragraph(f"Signature: _________________________")
    doc.add_paragraph(f"Date: _________________________")
    
    return doc


def create_service_agreement_template():
    """Create a sample Service Agreement template with placeholders."""
    doc = Document()
    
    # Title
    title = doc.add_heading('SERVICE AGREEMENT', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Introduction
    doc.add_paragraph(
        f"This Service Agreement (\"Agreement\") is made effective as of {{{{EffectiveDate}}}}, "
        f"by and between <<ClientName>> (\"Client\"), located at <<ClientAddress>>, "
        f"and <<ServiceProviderName>> (\"Service Provider\"), located at <<ServiceProviderAddress>>."
    )
    
    doc.add_paragraph()
    
    # Services
    doc.add_heading('1. SERVICES', 1)
    doc.add_paragraph(
        f"Service Provider agrees to provide the following services to Client: <<ServiceDescription>>"
    )
    doc.add_paragraph(
        f"The services shall commence on {{{{StartDate}}}} and continue until {{{{EndDate}}}}, "
        f"unless earlier terminated as provided herein."
    )
    
    # Compensation
    doc.add_heading('2. COMPENSATION', 1)
    doc.add_paragraph(
        f"In consideration for the services rendered, Client shall pay Service Provider:"
    )
    doc.add_paragraph(
        f"(a) A fee of $<<ServiceFee>> per <<PaymentPeriod>>;",
        style='List Bullet'
    )
    doc.add_paragraph(
        f"(b) Payment shall be due within <<PaymentTerms>> days of invoice date;",
        style='List Bullet'
    )
    doc.add_paragraph(
        f"(c) Late payments shall incur a fee of <<LateFeePercent>>% per month.",
        style='List Bullet'
    )
    
    # Term and Termination
    doc.add_heading('3. TERM AND TERMINATION', 1)
    doc.add_paragraph(
        f"Either party may terminate this Agreement with {{{{TerminationNoticeDays}}}} days written notice. "
        f"Upon termination, Client shall pay Service Provider for all services performed up to the termination date."
    )
    
    # Independent Contractor
    doc.add_heading('4. INDEPENDENT CONTRACTOR', 1)
    doc.add_paragraph(
        f"Service Provider is an independent contractor and not an employee of Client. "
        f"Service Provider shall be responsible for all taxes, insurance, and benefits."
    )
    
    # Confidentiality
    doc.add_heading('5. CONFIDENTIALITY', 1)
    doc.add_paragraph(
        f"Service Provider agrees to maintain the confidentiality of all Client information and "
        f"not to disclose such information to any third party without prior written consent."
    )
    
    # Liability
    doc.add_heading('6. LIMITATION OF LIABILITY', 1)
    doc.add_paragraph(
        f"Service Provider's total liability under this Agreement shall not exceed $<<LiabilityLimit>>. "
        f"Neither party shall be liable for indirect, incidental, or consequential damages."
    )
    
    # Governing Law
    doc.add_heading('7. GOVERNING LAW', 1)
    doc.add_paragraph(
        f"This Agreement shall be governed by the laws of [JURISDICTION_STATE]. "
        f"Any disputes shall be resolved in the courts of <<VenueCity>>, [JURISDICTION_STATE]."
    )
    
    # Entire Agreement
    doc.add_heading('8. ENTIRE AGREEMENT', 1)
    doc.add_paragraph(
        f"This Agreement constitutes the entire agreement between the parties and supersedes all prior "
        f"negotiations, representations, or agreements, whether written or oral."
    )
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Signatures
    doc.add_heading('SIGNATURES', 1)
    doc.add_paragraph()
    
    # Client
    doc.add_paragraph("CLIENT:")
    doc.add_paragraph(f"<<ClientName>>")
    doc.add_paragraph()
    doc.add_paragraph(f"By: _________________________")
    doc.add_paragraph(f"Name: <<ClientSignatoryName>>")
    doc.add_paragraph(f"Title: <<ClientSignatoryTitle>>")
    doc.add_paragraph(f"Date: _________________________")
    
    doc.add_paragraph()
    
    # Service Provider
    doc.add_paragraph("SERVICE PROVIDER:")
    doc.add_paragraph(f"<<ServiceProviderName>>")
    doc.add_paragraph()
    doc.add_paragraph(f"By: _________________________")
    doc.add_paragraph(f"Name: <<ProviderSignatoryName>>")
    doc.add_paragraph(f"Title: <<ProviderSignatoryTitle>>")
    doc.add_paragraph(f"Date: _________________________")
    
    return doc


def main():
    """Generate sample templates."""
    # Create sample_templates directory
    os.makedirs('sample_templates', exist_ok=True)
    
    print("Generating sample templates...")
    
    # Create NDA template
    nda_doc = create_nda_template()
    nda_path = os.path.join('sample_templates', 'nda_template.docx')
    nda_doc.save(nda_path)
    print(f"✅ Created: {nda_path}")
    
    # Create Service Agreement template
    service_doc = create_service_agreement_template()
    service_path = os.path.join('sample_templates', 'service_agreement_template.docx')
    service_doc.save(service_path)
    print(f"✅ Created: {service_path}")
    
    print("\n✨ Sample templates generated successfully!")
    print("You can now upload these templates to the Legal Template Assistant app.")


if __name__ == "__main__":
    main()
