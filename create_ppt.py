
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import os

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

# Theme colors
DARK_BLUE = RGBColor(15, 35, 65)
BLUE = RGBColor(30, 100, 170)
LIGHT_BLUE = RGBColor(220, 235, 250)
WHITE = RGBColor(255, 255, 255)
BLACK = RGBColor(30, 30, 30)

def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.fill.background()

def add_text(slide, text, x, y, w, h, size=22,
             color=BLACK, bold=False, align=None):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.08)

    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color

    if align is not None:
        p.alignment = align

    return box

def add_slide(title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    # Header
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0, 0, prs.slide_width, Inches(1.15)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_BLUE
    header.line.fill.background()

    add_text(
        slide, title, 0.55, 0.25, 12.2, 0.7,
        28, WHITE, True
    )

    # Content
    box = slide.shapes.add_textbox(
        Inches(0.8), Inches(1.65),
        Inches(11.8), Inches(5.2)
    )
    tf = box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(21)
        p.font.color.rgb = BLACK
        p.space_after = Pt(20)

    # Footer
    add_text(
        slide, "PS18 | WHY YZ Internship 2026",
        0.8, 7.05, 11.8, 0.25, 11, BLUE
    )

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

header = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE,
    0, 0, prs.slide_width, prs.slide_height
)
header.fill.solid()
header.fill.fore_color.rgb = DARK_BLUE
header.line.fill.background()

add_text(
    slide,
    "V2V OFF-HIGHWAY CONNECTIVITY",
    1.0, 2.0, 11.3, 1.0,
    34, WHITE, True, PP_ALIGN.CENTER
)
add_text(
    slide,
    "Vehicle-to-Vehicle Communication and Safety System",
    1.0, 3.15, 11.3, 0.7,
    22, LIGHT_BLUE, False, PP_ALIGN.CENTER
)
add_text(
    slide,
    "WHY YZ Internship 2026",
    1.0, 4.5, 11.3, 0.5,
    20, WHITE, False, PP_ALIGN.CENTER
)

# Slide 2: Introduction
add_slide("1. Introduction", [
    "V2V means Vehicle-to-Vehicle communication.",
    "It enables vehicles to exchange information wirelessly.",
    "The project focuses on off-highway vehicle connectivity.",
    "It improves vehicle awareness, safety and communication.",
    "The system monitors vehicle movement and communication conditions."
])

# Slide 3: Problem Statement
add_slide("2. Problem Statement", [
    "Off-highway vehicles operate in changing and challenging environments.",
    "Limited visibility can increase the possibility of vehicle collisions.",
    "Vehicles need timely information about nearby vehicles.",
    "Poor communication can affect safety alerts.",
    "A monitoring system is required for collision detection and connectivity."
])

# Slide 4: Objectives
add_slide("3. Project Objectives", [
    "Monitor vehicle position, speed and movement.",
    "Detect potential collision risks dynamically.",
    "Generate emergency warnings for nearby vehicles.",
    "Evaluate V2V communication performance.",
    "Display system information through an interactive dashboard."
])

# Slide 5: System Architecture
add_slide("4. System Architecture", [
    "Input: Vehicle movement and position dataset.",
    "Processing: Distance calculation between vehicles.",
    "Collision detection: Classify risk as High, Medium or Low.",
    "Communication: Evaluate latency, packet delivery and throughput.",
    "Output: Emergency alerts and dashboard visualizations."
])

# Slide 6: Technologies
add_slide("5. Technologies Used", [
    "Python – Main programming language.",
    "Pandas and NumPy – Dataset processing and calculations.",
    "Streamlit – Interactive dashboard development.",
    "Matplotlib / Streamlit charts – Data visualization.",
    "Visual Studio Code – Development environment.",
    "CSV datasets – Vehicle and communication information."
])

# Slide 7: Vehicle Movement
add_slide("6. Vehicle Movement Monitoring", [
    "Reads vehicle movement information from CSV datasets.",
    "Tracks vehicle ID and time.",
    "Uses X and Y coordinates to represent vehicle position.",
    "Monitors vehicle speed and direction.",
    "Provides movement information for other system modules."
])

# Slide 8: Collision Detection
add_slide("7. Dynamic Collision Detection", [
    "Calculates distance between vehicle pairs.",
    "Identifies potential collision risks using distance thresholds.",
    "High Risk: Distance less than or equal to 50 metres.",
    "Medium Risk: Distance greater than 50 and less than or equal to 150 metres.",
    "Low Risk: Distance greater than 150 metres."
])

# Slide 9: Emergency Warning
add_slide("8. Dynamic Emergency Warning System", [
    "Monitors nearby vehicle distance and collision risk.",
    "Generates emergency warning messages.",
    "Displays risk level and warning information.",
    "Tracks alert status.",
    "Helps improve awareness of potential collision situations."
])

# Slide 10: Communication Performance
add_slide("9. V2V Communication Performance", [
    "Evaluates vehicle communication conditions.",
    "Measures communication latency.",
    "Calculates packet delivery percentage and packet loss.",
    "Monitors signal strength and throughput.",
    "Classifies communication status as Excellent, Moderate or Poor."
])

# Slide 11: Dashboard
add_slide("10. Interactive Dashboard", [
    "Developed using Streamlit.",
    "Overview displays system information.",
    "Vehicle Movement displays position and speed data.",
    "Collision Detection and Emergency Warnings display safety information.",
    "Communication Performance and V2V Connectivity display communication records."
])

# Slide 12: Results
add_slide("11. Project Results", [
    "Dynamic collision risk dataset generated successfully.",
    "Emergency warning dataset generated successfully.",
    "Communication performance metrics calculated.",
    "Vehicle movement information visualized.",
    "Dashboard sections tested successfully."
])

# Slide 13: Applications
add_slide("12. Applications", [
    "Construction and mining vehicle operations.",
    "Agricultural and industrial off-highway vehicles.",
    "Vehicle safety and collision awareness.",
    "Fleet monitoring and connectivity analysis.",
    "Coordinated vehicle operations in work environments."
])

# Slide 14: Conclusion
add_slide("13. Conclusion", [
    "The project demonstrates a software-based V2V connectivity system.",
    "It combines vehicle movement monitoring and collision risk detection.",
    "It generates emergency warnings and evaluates communication performance.",
    "The interactive dashboard presents the generated results.",
    "The system provides a foundation for safer off-highway vehicle coordination."
])

# Save presentation
output_folder = os.path.join(os.path.dirname(__file__), "PPT")
os.makedirs(output_folder, exist_ok=True)

output_path = os.path.join(
    output_folder,
    "PS18_V2V_Off_Highway_Connectivity.pptx"
)

prs.save(output_path)

print("\nPOWERPOINT CREATED SUCCESSFULLY!")
print(output_path)
