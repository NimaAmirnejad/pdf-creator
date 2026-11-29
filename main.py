from fpdf import FPDF
import pandas as pd


def create_pdf(input_csv="topics.csv", output_file="output.pdf"):
    pdf = FPDF(orientation="P", unit="mm", format="A4")

    df = pd.read_csv(input_csv)

    for _, row in df.iterrows():
        pdf.add_page()

        pdf.set_font(family="Times", style="B", size=24)
        pdf.set_text_color(100, 10, 100)
        pdf.cell(w=0, h=12, txt=row["Topic"], align="L", ln=1)
        pdf.line(10, 21, 200, 21)

    pdf.output(output_file)


if __name__ == "__main__":
    create_pdf()
    print("PDF saved to output.pdf")
