from pptx import Presentation
from pptx.util import Inches, Pt

# Create Presentation
prs = Presentation()

# Slide data
slides = [
    ("COVID-19 Patient Prediction Using Decision Tree",
     "AI & ML Mini Project\n\nName: Jahnavi Ellinki"),

    ("Introduction",
     "• COVID-19 patient data analysis\n"
     "• Machine Learning based prediction\n"
     "• Decision Tree algorithm is used."),

    ("Objectives",
     "• Analyze patient dataset\n"
     "• Check missing values\n"
     "• Generate graphs\n"
     "• Predict COVID-19 results using Machine Learning"),

    ("Dataset Description",
     "Features:\n"
     "• Patient_ID\n"
     "• Age\n"
     "• Gender\n"
     "• Fever\n"
     "• Cough\n"
     "• Breathing Problem\n"
     "• Diabetes\n"
     "• Blood Pressure\n"
     "• Heart Disease\n"
     "• COVID Result"),

    ("Technologies Used",
     "• Python\n"
     "• Pandas\n"
     "• Matplotlib\n"
     "• Scikit-learn\n"
     "• VS Code"),

    ("Methodology",
     "1. Load Dataset\n"
     "2. Data Preprocessing\n"
     "3. Data Visualization\n"
     "4. Label Encoding\n"
     "5. Train-Test Split\n"
     "6. Decision Tree Model\n"
     "7. Prediction\n"
     "8. Accuracy Evaluation"),

    ("Graphs",
     "Insert these images:\n"
     "• covid_result_bar.png\n"
     "• gender_pie.png\n"
     "• age_histogram.png\n"
     "• fever_bar.png"),

    ("Machine Learning",
     "Algorithm Used:\n"
     "Decision Tree Classifier\n\n"
     "Accuracy: 100.0%"),

    ("Conclusion",
     "The project successfully analyzed the dataset,\n"
     "generated graphs, and predicted COVID-19\n"
     "results with 100% accuracy on the sample dataset."),

    ("Thank You",
     "Questions?")
]

# Create slides
for title, content in slides:
    layout = prs.slide_layouts[1]  # Title and Content
    slide = prs.slides.add_slide(layout)

    slide.shapes.title.text = title

    body = slide.placeholders[1].text_frame
    body.clear()

    p = body.paragraphs[0]
    p.text = content
    p.font.size = Pt(22)

# Save Presentation
prs.save("COVID19_Project_Presentation.pptx")

print("Presentation created successfully!")