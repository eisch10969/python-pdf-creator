from fpdf import FPDF
proyecto= input("ingrese nombre del proyecto: ")
descripcion= input("ingrese descripcion del proyecto: ")
horas= input("ingrese horas trabajadas: ")
costo_por_hora= input("ingrese costo por hora: ")
total= int(horas) * int(costo_por_hora)
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.text(60, 10, str(proyecto))

pdf.text(100, 90, str(descripcion))
pdf.text(100, 100, "El costo por hora es: "+str(costo_por_hora))
pdf.text(100, 110, "Horas trabajadas: "+str(horas))

pdf.text(100, 120, f"El total a pagar es: {total}")

pdf.output("primerPDF.pdf")
