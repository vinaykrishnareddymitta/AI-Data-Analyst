from fpdf import FPDF



def create_report(text):


    pdf=FPDF()

    pdf.add_page()



    pdf.set_font(
    "Arial",
    size=12
    )


    pdf.multi_cell(
    0,
    10,
    text
    )


    pdf.output(
    "reports/report.pdf"
    )


    return "report created"