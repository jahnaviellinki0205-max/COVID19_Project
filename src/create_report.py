from docx import Document
from docx.shared import Pt

# Create document
doc = Document()

# Title
title = doc.add_heading("COVID-19 Patient Prediction Using Decision Tree", level=1)
title.runs[0].font.size = Pt(20)

doc.add_paragraph("Name : Jahnavi Ellinki")
doc.add_paragraph("Department : CSE (AI & ML)")
doc.add_paragraph("")

# Abstract
doc.add_heading("1. Abstract", level=2)
doc.add_paragraph(
    "This project analyzes a COVID-19 patient dataset using Machine Learning. "
    "The dataset is explored, visualized using graphs, and a Decision Tree "
    "classifier is trained to predict COVID-19 test results."
)

# Objective
doc.add_heading("2. Objectives", level=2)
doc.add_paragraph("• Analyze COVID-19 patient data")
doc.add_paragraph("• Check missing values")
doc.add_paragraph("• Visualize the dataset")
doc.add_paragraph("• Train a Decision Tree model")
doc.add_paragraph("• Predict COVID-19 results")

# Technologies
doc.add_heading("3. Technologies Used", level=2)
doc.add_paragraph("• Python")
doc.add_paragraph("• Pandas")
doc.add_paragraph("• Matplotlib")
doc.add_paragraph("• Scikit-learn")
doc.add_paragraph("• Visual Studio Code")

# Dataset
doc.add_heading("4. Dataset Description", level=2)
table = doc.add_table(rows=1, cols=2)
table.style = "Table Grid"

hdr = table.rows[0].cells
hdr[0].text = "Feature"
hdr[1].text = "Description"

rows = [
    ("Patient_ID", "Unique Patient ID"),
    ("Age", "Patient Age"),
    ("Gender", "Male / Female"),
    ("Fever", "Yes / No"),
    ("Cough", "Yes / No"),
    ("Breathing_Problem", "Yes / No"),
    ("Diabetes", "Yes / No"),
    ("Blood_Pressure", "Yes / No"),
    ("Heart_Disease", "Yes / No"),
    ("COVID_Result", "Positive / Negative")
]

for feature, desc in rows:
    cells = table.add_row().cells
    cells[0].text = feature
    cells[1].text = desc

# Methodology
doc.add_heading("5. Methodology", level=2)
steps = [
    "Load Dataset",
    "Check Missing Values",
    "Statistical Analysis",
    "Generate Graphs",
    "Label Encoding",
    "Train-Test Split",
    "Decision Tree Training",
    "Prediction",
    "Accuracy Evaluation"
]

for step in steps:
    doc.add_paragraph(step, style="List Bullet")

# Results
doc.add_heading("6. Results", level=2)
doc.add_paragraph("Algorithm Used : Decision Tree")
doc.add_paragraph("Accuracy : 100.0%")

# Advantages
doc.add_heading("7. Advantages", level=2)
doc.add_paragraph("• Fast prediction")
doc.add_paragraph("• Easy to understand")
doc.add_paragraph("• High accuracy on sample dataset")
doc.add_paragraph("• Simple implementation")

# Future Scope
doc.add_heading("8. Future Scope", level=2)
doc.add_paragraph("• Use larger datasets")
doc.add_paragraph("• Compare multiple ML algorithms")
doc.add_paragraph("• Deploy as a web application")

# Conclusion
doc.add_heading("9. Conclusion", level=2)
doc.add_paragraph(
    "The project successfully analyzed COVID-19 patient data and predicted "
    "COVID-19 test results using the Decision Tree algorithm. The model "
    "achieved 100% accuracy on the provided sample dataset."
)

# Save report
doc.save("COVID19_Project_Report.docx")

print("Report created successfully!")