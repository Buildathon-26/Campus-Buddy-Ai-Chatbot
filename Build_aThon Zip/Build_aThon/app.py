from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

responses = {
    "admission": "Admissions start in June.",
    "fees": "The annual fees are ₹80,000.",
    "hostel": "Hostel facility is available for boys and girls.",
    "library": "Library timing is 9 AM to 6 PM.",
    "placement": "Top companies visit every year for placements.",
    "courses": "Our college offers B.Tech, MBA, MCA and Diploma Programs.",
    "departments": "The college has departments including CSE, CE, ETE, Electrical, and Mechanical.",
    "faculty": "Our faculty members are experienced and highly qualified in their respective fields.",
    "canteen": "The college has a hygienic canteen serving breakfast, lunch, snacks, and beverages.",
    "transport": "The college is well connected by road and rail.",
    "scholarship": "Government and merit-based scholarships are available for eligible students.",
    "sports": "The campus has facilities for cricket, football, volleyball, badminton.",
    "events": "The college conducts technical fests, cultural events, workshops, and hackathons throughout the year.",
    "contact": "You can contact the admission office during working hours or visit the college website.",
    "principal": "The Principal's office is open on all working days during office hours.",
    "campus": "The campus provides Wi-Fi, smart classrooms, laboratories, a library, hostels, and sports facilities.",
    "timing": "College working hours are from 9:00 AM to 4:30 PM, Monday to Friday.",
    "attendance": "Students are required to maintain at least 75% attendance as per college rules.",
    "exam": "Semester examinations are conducted as per the academic calendar.",
    "internship": "Students are encouraged to participate in internships through the placement cell.",
    "location": "The college is located at Fr. C. Rodrigues Institute of Technology (FCRIT) in the Agnel Technical Education Complex, Sector 9-A, Vashi, Navi Mumbai, Maharashtra 400703. It is situated near Noor Masjid.",
    "labs": "The college has well equipped laboratories for all major departments.",
    "highest package": "Placement packages vary each year depending on the recruiting companies and student performance.",
    "vision": "FCRIT aims to provide quality technical education and develop socially responsible engineers.",
    "recruiters": "Many reputed companies visit FCRIT for campus recruitment every year.",
    "affiliation": "FCRIT is affiliated with the University of Mumbai.",
    "mission": "The college focuses on academic excellence, innovation, research, and ethical values.",
    "average package": "The average placement package varies each year based on placement statistics.",
    "id card": "Students should carry their college ID card while on campus.",
    "syllabus": "The syllabus is available on the University of Mumbai and college website.",
    "industrial visit": "Departments organize industrial visits to provide practical exposure.",
    "result": "Results are published by the University of Mumbai and shared by the college.",
    "hello": "Hello! Welcome to the FCRIT Chatbot. How can I help you today?",
    "help": "You can ask me about admissions, courses, fees, placements, library, timetable, events, scholarships, and more."
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def chatbot():
    msg = request.form["msg"].lower()

    for key in responses:
        if key in msg:
            return jsonify(responses[key])

    return jsonify("Sorry, I don't know this information. Please contact the college office.")


if __name__ == "__main__":
    app.run(debug=True)