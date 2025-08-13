from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy data
internships = [
    {"id": 1, "company": "Rainbow Tech", "role": "Junior Coder", "location": "Online"},
    {"id": 2, "company": "Happy Minds", "role": "Design Helper", "location": "New York"}
]

applications = []

@app.route('/')
def home():
    return render_template("index.html", internships=internships)

@app.route('/post', methods=['GET', 'POST'])
def post_internship():
    if request.method == 'POST':
        company = request.form['company']
        role = request.form['role']
        location = request.form['location']
        internships.append({
            "id": len(internships) + 1,
            "company": company,
            "role": role,
            "location": location
        })
        return redirect(url_for('home'))
    return render_template("post_internship.html")

@app.route('/apply/<int:internship_id>', methods=['GET', 'POST'])
def apply(internship_id):
    internship = next((i for i in internships if i["id"] == internship_id), None)
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        applications.append({"internship": internship, "name": name, "email": email})
        return redirect(url_for('home'))
    return render_template("apply.html", internship=internship)

@app.route('/review')
def review():
    return render_template("review.html", applications=applications)

if __name__ == '__main__':
    app.run(debug=True)
