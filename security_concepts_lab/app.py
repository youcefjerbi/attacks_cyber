from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Shared in-memory state for lab-only demonstrations.
student_grades = {"alice": 14, "bob": 12, "charlie": 16}
service_state = {"maintenance_mode": False}
tickets = [
    {"id": 1, "title": "Reset MFA device"},
    {"id": 2, "title": "Upgrade workstation"},
]
audit_log = []
profiles = []


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/reset")
def reset():
    student_grades.clear()
    student_grades.update({"alice": 14, "bob": 12, "charlie": 16})
    service_state["maintenance_mode"] = False
    tickets.clear()
    tickets.extend(
        [
            {"id": 1, "title": "Reset MFA device"},
            {"id": 2, "title": "Upgrade workstation"},
        ]
    )
    audit_log.clear()
    profiles.clear()
    return redirect(url_for("home"))


@app.get("/confidentiality")
def confidentiality():
    payroll = [
        {"employee": "Alice", "salary": "98000"},
        {"employee": "Bob", "salary": "89000"},
        {"employee": "Eve", "salary": "120000"},
    ]
    # Violation: sensitive payroll is exposed with no authentication.
    return render_template("confidentiality.html", payroll=payroll)


@app.route("/integrity", methods=["GET", "POST"])
def integrity():
    message = None
    if request.method == "POST":
        student = request.form.get("student", "").strip().lower()
        new_grade = request.form.get("grade", "").strip()
        if student in student_grades and new_grade.isdigit():
            # Violation: no authorization check before modifying grades.
            student_grades[student] = int(new_grade)
            message = f"Grade updated for {student}."
        else:
            message = "Invalid input."
    return render_template("integrity.html", grades=student_grades, message=message)


@app.route("/availability", methods=["GET", "POST"])
def availability():
    if request.method == "POST":
        # Violation: anyone can disable the service.
        service_state["maintenance_mode"] = not service_state["maintenance_mode"]
        return redirect(url_for("availability"))
    return render_template(
        "availability.html", maintenance_mode=service_state["maintenance_mode"]
    )


@app.get("/authenticity")
def authenticity():
    claimed_user = request.headers.get("X-User", "guest")
    signature = request.headers.get("X-Signature", "none")
    # Violation: system trusts claimed identity header without verification.
    trusted_identity = claimed_user
    return render_template(
        "authenticity.html",
        claimed_user=claimed_user,
        signature=signature,
        trusted_identity=trusted_identity,
    )


@app.route("/accountability", methods=["GET", "POST"])
def accountability():
    message = None
    if request.method == "POST":
        ticket_id = request.form.get("ticket_id", "").strip()
        if ticket_id.isdigit():
            tid = int(ticket_id)
            before = len(tickets)
            tickets[:] = [t for t in tickets if t["id"] != tid]
            if len(tickets) < before:
                # Violation: destructive action occurs but no audit record.
                message = f"Ticket {tid} deleted with no audit trail."
            else:
                message = "Ticket not found."
        else:
            message = "Invalid ticket id."
    return render_template(
        "accountability.html", tickets=tickets, audit_log=audit_log, message=message
    )


@app.route("/privacy", methods=["GET", "POST"])
def privacy():
    message = None
    if request.method == "POST":
        entry = {
            "name": request.form.get("name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "dob": request.form.get("dob", "").strip(),
            "ssn": request.form.get("ssn", "").strip(),
            "medical_note": request.form.get("medical_note", "").strip(),
        }
        # Violation: excessive sensitive data collection and public exposure.
        profiles.append(entry)
        message = "Profile stored and publicly visible to all users."
    return render_template("privacy.html", profiles=profiles, message=message)


if __name__ == "__main__":
    # Local-only training app.
    app.run(host="127.0.0.1", port=5002, debug=True)
