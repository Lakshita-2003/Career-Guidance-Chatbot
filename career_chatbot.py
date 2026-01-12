print("======================================")
print("🎓 Welcome to Career Guidance Chatbot 🎓")
print("======================================\n")

# Ask basic details
name = input("Enter your name: ").strip()
print(f"\nHello {name}! I will help you explore career options.\n")

# Ask interests
print("Select your main interest area:")
print("1. Technology")
print("2. Medical / Biology")
print("3. Business / Management")
print("4. Arts / Design")
print("5. Government / Public Service")

interest = input("Enter choice (1-5): ").strip()

# Ask favorite subject
subject = input("\nEnter your favorite subject: ").strip().lower()

# Ask strength
strength = input("\nWhat is your strongest skill? (e.g. problem-solving, creativity, communication): ").strip().lower()

print("\n🔍 Analyzing your responses...\n")

# Career logic
if interest == "1":
    print("💡 Suggested Career Paths:")
    print("- Software Engineer")
    print("- Data Analyst")
    print("- Artificial Intelligence Engineer")
    print("- Cyber Security Analyst")

    print("\n📘 Required Skills:")
    print("- Programming (Python, Java, C++)")
    print("- Logical thinking")
    print("- Problem solving")

    print("\n🎓 Recommended Courses:")
    print("- B.Tech / B.Sc in Computer Science")
    print("- Online courses on Python & AI")

elif interest == "2":
    print("💡 Suggested Career Paths:")
    print("- Doctor")
    print("- Biotechnologist")
    print("- Medical Lab Technician")
    print("- Research Scientist")

    print("\n📘 Required Skills:")
    print("- Biology knowledge")
    print("- Analytical thinking")
    print("- Patience and dedication")

    print("\n🎓 Recommended Courses:")
    print("- MBBS")
    print("- B.Sc Biotechnology")
    print("- B.Sc Biology")

elif interest == "3":
    print("💡 Suggested Career Paths:")
    print("- Business Analyst")
    print("- Marketing Manager")
    print("- Entrepreneur")
    print("- Financial Analyst")

    print("\n📘 Required Skills:")
    print("- Communication skills")
    print("- Leadership")
    print("- Decision making")

    print("\n🎓 Recommended Courses:")
    print("- BBA")
    print("- MBA")
    print("- Finance & Marketing courses")

elif interest == "4":
    print("💡 Suggested Career Paths:")
    print("- Graphic Designer")
    print("- UI/UX Designer")
    print("- Animator")
    print("- Content Creator")

    print("\n📘 Required Skills:")
    print("- Creativity")
    print("- Design tools (Photoshop, Figma)")
    print("- Visual thinking")

    print("\n🎓 Recommended Courses:")
    print("- BFA (Bachelor of Fine Arts)")
    print("- Design & Animation courses")

elif interest == "5":
    print("💡 Suggested Career Paths:")
    print("- Civil Services (UPSC)")
    print("- Defense Services")
    print("- Public Administration Officer")
    print("- Teaching (Government sector)")

    print("\n📘 Required Skills:")
    print("- General knowledge")
    print("- Discipline")
    print("- Leadership")

    print("\n🎓 Recommended Courses:")
    print("- BA / B.Sc / B.Com")
    print("- Civil Services preparation courses")

else:
    print("❌ Invalid choice. Please restart the chatbot.")

print("\n✨ Career guidance completed. Best of luck for your future!")
print("======================================")
