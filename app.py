
import streamlit as st
from pathlib import Path
from urllib.parse import quote

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="S.K.ART INTERIOR WORKS",
    page_icon="🏠",
    layout="wide"
)

BUSINESS_NAME = "S.K.ART INTERIOR WORKS"
TAGLINE = "Transforming Houses Into Beautiful Homes"
EXPERIENCE = "20+ Years of Experience"

PHONE_NUMBER = "918779725684"
PHONE_DISPLAY = "8779725684"
EMAIL = "hariom.hv35@gmail.com"

WHATSAPP_LINK = (
    f"https://wa.me/{PHONE_NUMBER}"
    "?text=" + quote("Hello, I am interested in your interior work.")
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background-color: #f7f3eb;
    color: #35251c;
    font-family: 'Poppins', sans-serif;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif;
    color: #4b3021;
}

.navbar {
    background: #35251c;
    padding: 17px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 25px;
}

.navbar a {
    color: #f5dfb5 !important;
    text-decoration: none;
    margin: 0 13px;
    font-weight: 500;
    font-size: 14px;
}

.hero {
    background: linear-gradient(120deg, #35251c, #755039);
    padding: 75px 25px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 35px;
}

.hero h1 {
    color: #f7dfb3;
    font-size: 44px;
    margin-bottom: 12px;
}

.hero p {
    color: #fff4e3;
    font-size: 18px;
}

.hero-tag {
    color: #e8c78f;
    font-weight: 600;
    letter-spacing: 2px;
}

.section-title {
    text-align: center;
    margin-top: 45px;
    margin-bottom: 8px;
    font-size: 34px;
}

.section-subtitle {
    text-align: center;
    color: #806b5b;
    margin-bottom: 25px;
}

.service-card {
    background: #fffdf8;
    border: 1px solid #e5d5bd;
    border-radius: 13px;
    padding: 23px 18px;
    min-height: 175px;
    margin-bottom: 18px;
    box-shadow: 0 3px 12px rgba(50, 30, 15, 0.05);
}

.service-card h3 {
    font-size: 20px;
    margin-bottom: 10px;
}

.service-card p {
    color: #6d5b4c;
    font-size: 14px;
}

.info-card {
    background: #fffdf8;
    border-left: 4px solid #a87945;
    border-radius: 10px;
    padding: 18px;
    margin-bottom: 12px;
}

.experience-box {
    background: #493225;
    color: #f8e5c5;
    padding: 35px 20px;
    text-align: center;
    border-radius: 15px;
    margin-top: 20px;
}

.experience-box h2 {
    color: #f3d39f;
    font-size: 38px;
}

.project-caption {
    text-align: center;
    color: #5b4030;
    font-weight: 500;
    margin-top: 7px;
    margin-bottom: 20px;
}

.contact-box {
    background: #493225;
    color: white;
    padding: 35px 20px;
    text-align: center;
    border-radius: 15px;
}

.contact-box h2 {
    color: #f3d39f;
}

.contact-box p {
    color: #fff4e3;
}

.footer {
    background: #35251c;
    color: #e9d7bd;
    padding: 22px;
    text-align: center;
    border-radius: 12px;
    margin-top: 40px;
}

.stButton button, .stLinkButton a {
    background-color: #a87945 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

.stButton button:hover, .stLinkButton a:hover {
    background-color: #80562f !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------

st.markdown("""
<div class="navbar">
    <a href="#home">HOME</a>
    <a href="#about">ABOUT US</a>
    <a href="#services">SERVICES</a>
    <a href="#experience">EXPERIENCE</a>
    <a href="#projects">PROJECTS</a>
    <a href="#contact">CONTACT</a>
</div>
""", unsafe_allow_html=True)


# ---------------- HOME ----------------

st.markdown('<div id="home"></div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
    <p class="hero-tag">QUALITY • CREATIVITY • TRUST</p>
    <h1>{BUSINESS_NAME}</h1>
    <p>{TAGLINE}</p>
    <p><b>{EXPERIENCE}</b></p>
</div>
""", unsafe_allow_html=True)


# ---------------- ABOUT US ----------------

st.markdown('<div id="about"></div>', unsafe_allow_html=True)

st.markdown(
    '<h2 class="section-title">About Us</h2>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="section-subtitle">Creating beautiful spaces with quality workmanship</p>',
    unsafe_allow_html=True
)

st.write("""
S.K. ART INTERIOR WORKS

Transforming Spaces, Creating Beautiful Living

S.K. ART INTERIOR WORKS is a professional interior design and renovation service provider dedicated to transforming houses, offices, and commercial spaces into beautiful, comfortable, and functional environments.

We specialize in delivering quality workmanship, creative designs, and reliable services according to our clients' requirements and budgets. From modern interior solutions to complete renovation projects, we focus on every detail to ensure customer satisfaction.

Our Services

- Interior & Carpentry Work: Custom furniture, modular kitchens, wardrobes, TV units, wooden work, and complete interior solutions.
- POP Work: POP ceiling, false ceilings, decorative designs, and wall finishing.
- Civil Work: Home renovation, flooring, tiling, partition work, and general civil construction.
- Painting Work: Interior and exterior painting, wall finishing, texture painting, and colour combinations.

Why Choose Us?

- Quality materials and professional workmanship.
- Creative and modern interior solutions.
- Affordable and transparent pricing.
- Timely project completion.
- Customer satisfaction is our priority.

Our Mission

To turn our customers' ideas into reality by providing quality interior, carpentry, POP, civil, and painting services with dedication and attention to detail.

S.K. ART INTERIOR WORKS – Your Space, Our Creativity!
""")


# ---------------- SERVICES ----------------

st.markdown('<div id="services"></div>', unsafe_allow_html=True)

st.markdown(
    '<h2 class="section-title">Our Services</h2>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="section-subtitle">Complete interior and home improvement solutions</p>',
    unsafe_allow_html=True
)

services = [
    (
        "🏠 Complete Home Interiors",
        "Interior planning and design solutions for different areas of your home."
    ),
    (
        "🪑 Custom Furniture",
        "Custom-made furniture designed according to your space and requirements."
    ),
    (
        "🪚 Carpentry Work",
        "Carpentry, woodwork, fittings, cabinets and furniture installation."
    ),
    (
        "🛏️ Bedroom Interiors",
        "Wardrobes, beds, storage units and bedroom interior work."
    ),
    (
        "🛋️ Living Room Interiors",
        "TV units, furniture, wall designs and living room improvements."
    ),
    (
        "🎨 POP Work",
        "Plaster of Paris work, false ceilings and decorative ceiling designs."
    ),
    (
        "🧱 Civil Work",
        "Home improvement, civil work, repair and renovation-related work."
    ),
    (
        "🖌️ Painting Work",
        "Interior and exterior painting, wall finishing and colour work."
    )
]

for start in range(0, len(services), 3):
    columns = st.columns(3)

    for col, service in zip(columns, services[start:start + 3]):
        with col:
            st.markdown(f"""
            <div class="service-card">
                <h3>{service[0]}</h3>
                <p>{service[1]}</p>
            </div>
            """, unsafe_allow_html=True)


# ---------------- OUR WORK ----------------

st.markdown(
    '<h2 class="section-title">Our Work & Expertise</h2>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="section-subtitle">A range of services for your home</p>',
    unsafe_allow_html=True
)

work_items = [
    "Complete home interior projects",
    "Custom furniture and wooden work",
    "Kitchen and bedroom interior solutions",
    "POP ceiling and decorative work",
    "Civil work and home renovation",
    "Interior and exterior painting",
    "Living room and storage designs",
    "Furniture fitting and finishing"
]

left, right = st.columns(2)

for index, item in enumerate(work_items):
    target = left if index % 2 == 0 else right
    with target:
        st.markdown(
            f'<div class="info-card">✓ &nbsp; {item}</div>',
            unsafe_allow_html=True
        )


# ---------------- WHY CHOOSE US ----------------

st.markdown(
    '<h2 class="section-title">Why Choose Us?</h2>',
    unsafe_allow_html=True
)

reasons = [
    ("20+ Years Experience", "More than two decades of practical experience."),
    ("Quality Work", "Focus on workmanship and finishing."),
    ("Custom Solutions", "Work planned around customer requirements."),
    ("Multiple Services", "Interior, carpentry, POP, civil and painting work.")
]

columns = st.columns(4)

for col, reason in zip(columns, reasons):
    with col:
        st.markdown(f"""
        <div class="service-card">
            <h3>{reason[0]}</h3>
            <p>{reason[1]}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- EXPERIENCE ----------------

st.markdown('<div id="experience"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="experience-box">
    <h2>20+ Years of Experience</h2>
    <p>Experience, dedication and quality workmanship in interior
    and home improvement projects.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- PROJECT GALLERY ----------------

st.markdown('<div id="projects"></div>', unsafe_allow_html=True)

st.markdown(
    '<h2 class="section-title">Our Projects</h2>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="section-subtitle">Explore our interior and renovation work</p>',
    unsafe_allow_html=True
)

base_folder = Path(__file__).parent
assets_folder = base_folder / "assets"
projects_folder = assets_folder / "projects"

image_extensions = {".jpg", ".jpeg", ".png", ".webp"}

project_images = []

for folder in [assets_folder, projects_folder]:
    if folder.exists():
        project_images.extend([
            file for file in folder.iterdir()
            if file.is_file() and file.suffix.lower() in image_extensions
        ])

project_images = sorted(set(project_images))

if project_images:

    if "show_all_projects" not in st.session_state:
        st.session_state.show_all_projects = False

    visible_images = (
        project_images
        if st.session_state.show_all_projects
        else project_images[:6]
    )

    gallery_columns = st.columns(3)

    for index, image_path in enumerate(visible_images):
        with gallery_columns[index % 3]:
            st.image(
                str(image_path),
                use_container_width=True
            )

            st.markdown(
                f'<p class="project-caption">Project {index + 1}</p>',
                unsafe_allow_html=True
            )

    if len(project_images) > 6:

        if not st.session_state.show_all_projects:
            if st.button(
                "See More Projects ↓",
                key="see_more_projects",
                use_container_width=True
            ):
                st.session_state.show_all_projects = True
                st.rerun()

        else:
            if st.button(
                "Show Less ↑",
                key="show_less_projects",
                use_container_width=True
            ):
                st.session_state.show_all_projects = False
                st.rerun()

else:
    st.info(
        "Project photos will appear here. Add your photos inside "
        "the assets/projects folder."
    )


# ---------------- CONTACT ----------------

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="contact-box">
    <h2>Contact Us</h2>
    <p>Have an interior or home improvement project in mind?</p>
    <p>Contact us to discuss your requirements.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

contact_col1, contact_col2, contact_col3 = st.columns(3)

with contact_col1:
    st.markdown("### 📞 Phone")
    st.write(PHONE_DISPLAY)
    st.link_button(
        "Call Us",
        f"tel:+{PHONE_NUMBER}",
        use_container_width=True
    )

with contact_col2:
    st.markdown("### 💬 WhatsApp")
    st.write(PHONE_DISPLAY)
    st.link_button(
        "Chat on WhatsApp",
        WHATSAPP_LINK,
        use_container_width=True
    )

with contact_col3:
    st.markdown("### ✉️ Email")
    st.write(EMAIL)
    st.link_button(
        "Send Email",
        f"mailto:{EMAIL}",
        use_container_width=True
    )


# ---------------- FOOTER ----------------

st.markdown(f"""
<div class="footer">
    <h3 style="color:#f3d39f;">{BUSINESS_NAME}</h3>
    <p>{TAGLINE}</p>
    <p>20+ Years of Experience</p>
    <p>© 2026 {BUSINESS_NAME}. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
