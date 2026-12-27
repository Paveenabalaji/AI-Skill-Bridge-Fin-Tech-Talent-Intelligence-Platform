import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# AI SKILLBRIDGE - FINTECH TALENT INTELLIGENCE
# ==========================================

st.set_page_config(
    page_title="AI SkillBridge | FinTech",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #091426;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #101e35;
}
h1, h2, h3 {
    color: #69d8ff !important;
}
.hero {
    background: linear-gradient(120deg,#123d67,#075985,#087f8c);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 20px;
}
.metric {
    background: #172b46;
    padding: 20px;
    border: 1px solid #285477;
    border-radius: 14px;
    text-align: center;
}
.small {
    color: #9fb4cc;
}
div.stButton > button {
    background: linear-gradient(90deg,#087cff,#00bda5);
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
defaults = {
    "logged_in": False,
    "role": "",
    "email": "",
    "applications": [],
    "posted_jobs": [],
    "camera_active": False,
    "mic_active": False,
    "notifications": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- SAMPLE DATA ----------
base_jobs = [
    ["AI Banking Intern", "FinTech Bank",
     "Python, AI, SQL"],
    ["Cybersecurity Intern", "SecurePay",
     "Cybersecurity, Networks"],
    ["Data Analyst Intern", "FinanceX",
     "Python, SQL, Power BI"],
    ["Blockchain Developer", "BlockPay",
     "Blockchain, Python"],
    ["Digital Payments Intern", "PayTech",
     "UPI, APIs, SQL"],
    ["Financial AI Intern", "SmartFinance",
     "Python, Machine Learning, Banking"]
]

skills_list = [
    "Python", "SQL", "Artificial Intelligence",
    "Machine Learning", "Cybersecurity",
    "Blockchain", "Digital Payments",
    "Power BI", "Financial Analysis",
    "Cloud Computing", "Java", "Data Analytics"
]

# ---------- HELPER ----------
def metric_card(col, value, label):
    with col:
        st.markdown(
            f"""<div class="metric">
            <h2>{value}</h2>
            <p>{label}</p>
            </div>""",
            unsafe_allow_html=True
        )

def get_jobs():
    extra = st.session_state.posted_jobs
    return pd.DataFrame(
        base_jobs + extra,
        columns=["Opportunity", "Company", "Required Skills"]
    )

# ---------- LOGIN PAGE ----------
if not st.session_state.logged_in:

    st.markdown("""
    <div class="hero">
        <h1>🚀 AI SKILLBRIDGE</h1>
        <h3>FinTech Talent Intelligence Platform</h3>
        <p>Bridging the gap between Academia, Students and
        Financial Technology Industries through AI.</p>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1, 1])

    with left:
        st.subheader("🔐 Welcome Back")
        st.write("Login to access your intelligent career portal.")

        role = st.selectbox(
            "Choose your account",
            ["Student", "Company", "Admin"]
        )

        email = st.text_input("Email Address")
        password = st.text_input(
            "Password", type="password"
        )

        accounts = {
            "Student": ("student@skillbridge.in", "Skill@123"),
            "Company": ("company@skillbridge.in", "Company@123"),
            "Admin": ("admin@skillbridge.in", "Admin@123")
        }

        if st.button("LOGIN TO SKILLBRIDGE",
                     use_container_width=True):

            if (email, password) == accounts[role]:
                st.session_state.logged_in = True
                st.session_state.role = role
                st.session_state.email = email
                st.rerun()
            else:
                st.error("Incorrect demo login details.")

        st.info("""
        **Demo credentials**

        Student: student@skillbridge.in

        Password: Skill@123

        Company: company@skillbridge.in

        Password: Company@123

        Admin: admin@skillbridge.in

        Password: Admin@123
        """)

    with right:
        st.subheader("🌐 Our Vision")

        st.write("""
        AI SkillBridge is an intelligent ecosystem that
        connects students, academic institutions and
        FinTech companies.
        """)

        st.markdown("""
        - 🧠 AI-powered skill intelligence
        - 🎯 Personalized career recommendations
        - 🏦 Financial technology skill development
        - 💼 Industry and internship collaboration
        - 🔐 Digital security awareness
        - 📊 Data-driven talent assessment
        """)

    st.divider()
    st.caption("AI SkillBridge | Innovation through Intelligence")
    st.stop()

# ---------- SIDEBAR ----------
st.sidebar.markdown("# 🚀 AI SkillBridge")
st.sidebar.caption("FinTech Talent Intelligence")

st.sidebar.success(
    "Logged in: " + st.session_state.role
)

st.sidebar.write(st.session_state.email)

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.session_state.role = ""
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("Secure Demo Session")

# ---------- MAIN HEADER ----------
st.markdown("""
<div class="hero">
<h1>AI SKILLBRIDGE</h1>
<h3>Intelligent FinTech Career Ecosystem</h3>
<p>Discover Skills • Develop Talent • Connect Industries</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Session watermark: " + st.session_state.email
    + " | " + datetime.now().strftime("%d-%m-%Y %H:%M")
)

# ==========================================
# STUDENT PORTAL
# ==========================================

if st.session_state.role == "Student":

    tabs = st.tabs([
        "🏠 Dashboard",
        "🧠 AI Intelligence",
        "📷 Camera & Voice",
        "💼 Opportunities",
        "🏦 FinTech Academy",
        "🛡️ Security Centre",
        "📊 My Progress"
    ])

    # DASHBOARD
    with tabs[0]:

        st.subheader("Student Performance Overview")

        a, b, c, d = st.columns(4)

        metric_card(a, "82%", "Skill Readiness")
        metric_card(b, "12", "Skills Available")
        metric_card(c, "06", "Career Opportunities")
        metric_card(d, "76%", "Learning Progress")

        st.divider()

        st.subheader("Your Career Development")

        st.write("Learning progress")
        st.progress(0.76)

        st.success(
            "Recommended career pathway: "
            "Artificial Intelligence + Financial Technology"
        )

        st.subheader("Recommended Career Roles")

        roles = [
            "AI Banking Associate",
            "FinTech Data Analyst",
            "Financial Cybersecurity Analyst",
            "Digital Payment Developer",
            "Blockchain Application Developer"
        ]

        for item in roles:
            st.write("🎯 " + item)

        st.subheader("Latest Platform Notifications")

        st.info("New FinTech internship opportunities available.")
        st.info("Complete your skill assessment to improve your profile.")

    # AI INTELLIGENCE
    with tabs[1]:

        st.subheader("🧠 AI Skill Intelligence Engine")

        st.write(
            "Select your existing skills to calculate "
            "a demonstration skill compatibility score."
        )

        selected = st.multiselect(
            "Your current skills",
            skills_list,
            default=["Python", "SQL"]
        )

        target = st.selectbox(
            "Select your career goal",
            [
                "AI Banking Associate",
                "FinTech Data Analyst",
                "Cybersecurity Analyst",
                "Blockchain Developer",
                "Digital Payments Developer"
            ]
        )

        requirements = {
            "AI Banking Associate": [
                "Python", "Artificial Intelligence",
                "SQL", "Financial Analysis"
            ],
            "FinTech Data Analyst": [
                "Python", "SQL", "Power BI",
                "Data Analytics"
            ],
            "Cybersecurity Analyst": [
                "Cybersecurity", "Cloud Computing",
                "SQL"
            ],
            "Blockchain Developer": [
                "Blockchain", "Python", "Java"
            ],
            "Digital Payments Developer": [
                "Python", "SQL", "Digital Payments",
                "Cloud Computing"
            ]
        }

        if st.button("ANALYSE MY CAREER PROFILE"):

            needed = requirements[target]
            matched = set(selected).intersection(needed)
            missing = set(needed) - set(selected)

            score = int(len(matched) / len(needed) * 100)

            st.metric("Career Compatibility", str(score) + "%")
            st.progress(score / 100)

            st.write("### Matched Skills")

            if matched:
                for skill in sorted(matched):
                    st.success("✓ " + skill)
            else:
                st.info("No matching skills yet.")

            st.write("### Recommended Skills")

            for skill in sorted(missing):
                st.warning("Learn: " + skill)

            st.caption(
                "Prototype scoring demonstration, "
                "not a trained predictive AI model."
            )

        st.divider()

        st.subheader("📄 Resume Profile")

        resume = st.file_uploader(
            "Upload your resume",
            type=["pdf", "docx", "txt"]
        )

        if resume:
            st.success("Resume uploaded: " + resume.name)
            st.info(
                "Resume received. Automated resume parsing "
                "can be integrated in the next development phase."
            )

    # CAMERA AND MICROPHONE
    with tabs[2]:

        st.subheader("📷 Identity & Interview Studio")

        st.warning(
            "Camera and microphone are activated only when "
            "you choose to use them. Browser permission is required."
        )

        camera_tab, mic_tab = st.tabs([
            "Camera Studio", "Voice Studio"
        ])

        with camera_tab:

            st.subheader("Camera Access")

            start_camera = st.checkbox(
                "I consent to use my camera for this session"
            )

            if start_camera:

                st.session_state.camera_active = True

                st.success("🟢 Camera feature enabled by user.")

                photo = st.camera_input(
                    "Capture your student profile photo"
                )

                if photo:
                    st.image(
                        photo,
                        caption="Captured student profile image"
                    )
                    st.success("Profile photo captured.")

            else:
                st.session_state.camera_active = False
                st.info("Camera is currently inactive.")

            st.caption(
                "This camera capture is not continuous monitoring "
                "and cannot identify someone copying your screen."
            )

        with mic_tab:

            st.subheader("Voice Interview Practice")

            start_mic = st.checkbox(
                "I consent to record my interview answer"
            )

            if start_mic:

                st.session_state.mic_active = True

                st.success("🟢 Voice recording feature enabled.")

                if hasattr(st, "audio_input"):

                    audio = st.audio_input(
                        "Record your mock interview answer"
                    )

                    if audio:
                        st.audio(audio)
                        st.success("Interview audio captured.")

                else:
                    st.info(
                        "Update Streamlit to enable audio recording."
                    )

            else:
                st.session_state.mic_active = False
                st.info("Microphone is currently inactive.")

        st.divider()

        st.subheader("Session Status")

        st.write(
            "Camera: " +
            ("🟢 Enabled" if st.session_state.camera_active
             else "⚪ Inactive")
        )

        st.write(
            "Microphone: " +
            ("🟢 Enabled" if st.session_state.mic_active
             else "⚪ Inactive")
        )

    # INTERNSHIPS
    with tabs[3]:

        st.subheader("💼 FinTech Internship Marketplace")

        search = st.text_input(
            "Search by job title or company"
        )

        df = get_jobs()

        if search:
            df = df[
                df.astype(str).apply(
                    lambda row: row.str.contains(
                        search, case=False
                    ).any(),
                    axis=1
                )
            ]

        for i, job in df.iterrows():

            with st.container(border=True):

                st.markdown("### " + job["Opportunity"])
                st.write("🏢 Company:", job["Company"])
                st.write("Skills:", job["Required Skills"])

                if st.button("Apply Now", key="job_" + str(i)):

                    name = job["Opportunity"]

                    if name not in st.session_state.applications:
                        st.session_state.applications.append(name)
                        st.success("Application added successfully.")
                    else:
                        st.info("Already applied.")

    # FINTECH ACADEMY
    with tabs[4]:

        st.subheader("🏦 FinTech Learning Academy")

        courses = {
            "Digital Banking & UPI":
                "Digital banking, UPI and payment infrastructure.",

            "Financial Cybersecurity":
                "Online banking security and fraud prevention.",

            "Blockchain":
                "Distributed ledger technology and smart contracts.",

            "AI in Financial Services":
                "AI applications in banking and financial services.",

            "Financial Risk Management":
                "Introduction to credit, market and operational risk.",

            "Digital Identity":
                "Authentication, identity verification and digital trust."
        }

        for course, description in courses.items():

            with st.expander("📚 " + course):
                st.write(description)
                st.info("Educational demonstration module.")

        st.divider()

        st.subheader("FinTech Knowledge Challenge")

        question = st.radio(
            "What is the primary purpose of UPI?",
            [
                "Instant digital payments",
                "Photo editing",
                "Video streaming",
                "File storage"
            ]
        )

        if st.button("Submit Quiz"):

            if question == "Instant digital payments":
                st.success("Correct! Excellent work.")
            else:
                st.error("Incorrect. Try again.")

    # SECURITY CENTRE
    with tabs[5]:

        st.subheader("🛡️ Digital Trust & Security Centre")

        st.write(
            "Learn how to protect digital identities, "
            "financial information and online transactions."
        )

        security_items = [
            "Secure password practices",
            "UPI fraud awareness",
            "Phishing detection",
            "Digital identity protection",
            "Two-factor authentication",
            "Safe online banking"
        ]

        for item in security_items:
            st.write("🔐 " + item)

        st.divider()

        st.subheader("Demo Security Awareness Test")

        answer = st.radio(
            "Someone asks you to share your UPI PIN "
            "to receive money. What should you do?",
            [
                "Share the PIN",
                "Never share the PIN",
                "Send your OTP",
                "Give your password"
            ]
        )

        if st.button("Check Security Answer"):

            if answer == "Never share the PIN":
                st.success("Correct! Never share your UPI PIN.")
            else:
                st.error("Remember: Never share your UPI PIN.")

        st.info(
            "Integrity indicators are demonstration features. "
            "They do not provide plagiarism detection or "
            "unauthorized screen-copy detection."
        )

    # PROGRESS
    with tabs[6]:

        st.subheader("📊 Career Development Analytics")

        progress = pd.DataFrame({
            "Skill": [
                "Python", "SQL", "AI",
                "Cybersecurity", "Blockchain"
            ],
            "Progress": [85, 75, 65, 50, 40]
        })

        st.bar_chart(
            progress.set_index("Skill")
        )

        st.subheader("Application History")

        if st.session_state.applications:

            st.dataframe(
                pd.DataFrame({
                    "Opportunity": st.session_state.applications,
                    "Status": [
                        "Submitted"
                        for _ in st.session_state.applications
                    ]
                }),
                use_container_width=True
            )

        else:
            st.info("No applications submitted yet.")

# ==========================================
# COMPANY PORTAL
# ==========================================

elif st.session_state.role == "Company":

    st.subheader("🏢 Industry Recruitment Portal")

    tab1, tab2, tab3 = st.tabs([
        "Post Jobs", "Talent Discovery", "Recruitment Analytics"
    ])

    with tab1:

        st.subheader("Publish Internship Opportunity")

        company = st.text_input("Company Name")
        title = st.text_input("Job / Internship Title")

        needed = st.multiselect(
            "Required Skills",
            skills_list
        )

        if st.button("Publish Opportunity"):

            if company and title and needed:

                st.session_state.posted_jobs.append([
                    title, company, ", ".join(needed)
                ])

                st.success("Opportunity published successfully.")

            else:
                st.warning("Complete all fields.")

    with tab2:

        st.subheader("AI Talent Discovery")

        candidates = pd.DataFrame([
            ["Candidate A", "Python, SQL, AI", "82%"],
            ["Candidate B", "Cybersecurity, Networks", "88%"],
            ["Candidate C", "Python, Blockchain", "79%"],
            ["Candidate D", "SQL, Power BI, AI", "91%"]
        ], columns=[
            "Candidate", "Skills", "Demo Readiness"
        ])

        st.dataframe(
            candidates,
            use_container_width=True
        )

        st.info(
            "Illustrative candidate profiles, "
            "not actual student records."
        )

    with tab3:

        st.subheader("Recruitment Overview")

        a, b, c = st.columns(3)

        metric_card(a, "32", "Partner Companies")
        metric_card(b, "48", "Sample Opportunities")
        metric_card(c, "250", "Sample Student Profiles")

        st.bar_chart(
            pd.DataFrame({
                "Department": [
                    "AI", "Banking",
                    "Cybersecurity", "Data"
                ],
                "Candidates": [80, 65, 45, 90]
            }).set_index("Department")
        )

# ==========================================
# ADMIN PORTAL
# ==========================================

elif st.session_state.role == "Admin":

    st.subheader("🛡️ Platform Administration")

    a, b, c, d = st.columns(4)

    metric_card(a, "250", "Students")
    metric_card(b, "32", "Companies")
    metric_card(c, "48", "Opportunities")
    metric_card(d, "85%", "Demo Engagement")

    st.divider()

    st.subheader("Platform Analytics")

    analytics = pd.DataFrame({
        "Area": [
            "AI", "Digital Banking",
            "Cybersecurity", "Blockchain",
            "Data Analytics"
        ],
        "Students": [80, 90, 65, 45, 75]
    })

    st.bar_chart(
        analytics.set_index("Area")
    )

    st.subheader("Platform Management")

    st.write("✓ Student account overview")
    st.write("✓ Company opportunity management")
    st.write("✓ Career development analytics")
    st.write("✓ FinTech educational content")
    st.write("✓ Platform activity overview")

    st.info(
        "Sample administration dashboard. "
        "Real user management and database integration "
        "will be added in production development."
    )

# ---------- FOOTER ----------
st.divider()

st.markdown("""
<center>
<h3>🚀 AI SkillBridge</h3>
<p>FinTech Talent Intelligence Platform</p>
<p>Connecting Talent • Technology • Industry</p>
</center>
""", unsafe_allow_html=True)

st.caption(
    "Academic prototype | Demonstration data | "
    "No real financial transactions"
)
