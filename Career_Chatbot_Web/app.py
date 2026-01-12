import streamlit as st

# Page configuration
st.set_page_config(page_title="Career Guidance Chatbot", page_icon="🎓")

st.title("🎓 Career Guidance Chatbot")
st.write("Helping students choose the right career path")

st.divider()

# User inputs
name = st.text_input("Enter your name")

interest = st.selectbox(
    "Select your main interest area",
    [
        "Select",
        "Technology",
        "Medical / Biology",
        "Business / Management",
        "Arts / Design",
        "Government / Public Service"
    ]
)

subject = st.text_input("Enter your favorite subject")
strength = st.text_input("Enter your strongest skill")

# Button
if st.button("Get Career Guidance"):

    if name == "" or interest == "Select":
        st.error("Please enter all required details")
    else:
        st.success(f"Hello {name}! Here are your career suggestions 👇")

        st.subheader("💡 Suggested Career Paths")

        if interest == "Technology":
            st.write("- Software Engineer")
            st.write("- Data Analyst")
            st.write("- AI / ML Engineer")
            st.write("- Cyber Security Analyst")

            st.subheader("📘 Required Skills")
            st.write("- Programming (Python, Java)")
            st.write("- Logical thinking")
            st.write("- Problem solving")

            st.subheader("🎓 Recommended Courses")
            st.write("- B.Tech / B.Sc Computer Science")
            st.write("- Online Python & AI courses")

        elif interest == "Medical / Biology":
            st.write("- Doctor")
            st.write("- Biotechnologist")
            st.write("- Medical Researcher")
            st.write("- Lab Technician")

            st.subheader("📘 Required Skills")
            st.write("- Biology knowledge")
            st.write("- Research skills")
            st.write("- Dedication")

            st.subheader("🎓 Recommended Courses")
            st.write("- MBBS")
            st.write("- B.Sc Biotechnology")
            st.write("- B.Sc Biology")

        elif interest == "Business / Management":
            st.write("- Business Analyst")
            st.write("- Marketing Manager")
            st.write("- Entrepreneur")
            st.write("- Financial Analyst")

            st.subheader("📘 Required Skills")
            st.write("- Communication")
            st.write("- Leadership")
            st.write("- Decision making")

            st.subheader("🎓 Recommended Courses")
            st.write("- BBA")
            st.write("- MBA")
            st.write("- Finance & Marketing courses")

        elif interest == "Arts / Design":
            st.write("- Graphic Designer")
            st.write("- UI/UX Designer")
            st.write("- Animator")
            st.write("- Content Creator")

            st.subheader("📘 Required Skills")
            st.write("- Creativity")
            st.write("- Design thinking")
            st.write("- Visual skills")

            st.subheader("🎓 Recommended Courses")
            st.write("- BFA")
            st.write("- Design & Animation courses")

        elif interest == "Government / Public Service":
            st.write("- Civil Services (UPSC)")
            st.write("- Defense Services")
            st.write("- Government Teacher")
            st.write("- Public Administrator")

            st.subheader("📘 Required Skills")
            st.write("- General knowledge")
            st.write("- Discipline")
            st.write("- Leadership")

            st.subheader("🎓 Recommended Courses")
            st.write("- BA / B.Sc / B.Com")
            st.write("- Civil Services preparation")

        st.divider()
        st.write("✨ Best of luck for your future!")
