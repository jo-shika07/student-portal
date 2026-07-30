from flask import Flask, render_template, request
from pymongo import MongoClient

client = MongoClient('mongodb://127.0.0.1:27017/') 
db = client['student_db'] 
collection = db['students'] 

app = Flask(__name__) 

@app.route('/') 
def home(): 
    all_students = list(collection.find())
    return render_template('index.html', students=all_students) 

@app.route('/register', methods=['POST'])
@app.route('/student/register', methods=['POST'])
def register():
    sname = request.form['studentName']
    semail = request.form['studentEmail']
    sphone = request.form.get('studentPhone')
    sdepartment = request.form['studentDepartment']
    sgender = request.form.get('studentGender', 'Not specified')
    sskills = request.form.getlist('skills')

    student_data = {
        'name': sname,
        'email': semail,
        'phone': sphone,
        'department': sdepartment,
        'gender': sgender,
        'skills': sskills
    }
    
    # Insert to MongoDB
    collection.insert_one(student_data)
    
    # SAFEGUARD: Remove the raw MongoDB ObjectId so it doesn't break template formatting
    student_data.pop('_id', None)
    
    return render_template('success.html', data=student_data)

if __name__ == "__main__":
    app.run(debug=True)