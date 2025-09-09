from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store appointments in memory (later you can connect to a database)
appointments = []

@app.route("/")
def index():
    return render_template("index.html")   # your frontend HTML

@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name")
    phone = request.form.get("phone")
    style = request.form.get("style")

    if name and phone and style:
        appointments.append({
            "name": name,
            "phone": phone,
            "style": style
        })
        return redirect(url_for("success"))

    return "Error: Please fill all details", 400

@app.route("/success")
def success():
    return "<h2>✅ Appointment booked successfully!</h2><a href='/'>Back</a>"

@app.route("/appointments")
def show_appointments():
    # For admin to view all bookings
    return {"appointments": appointments}

if __name__ == "__main__":
    app.run(debug=True)
