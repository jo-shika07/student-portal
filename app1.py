from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# --- MONGODB CONNECTION SETTINGS ---
# Connect to the local MongoDB server we installed
client = MongoClient('mongodb://127.0.0.1:27017/') 
db = client['student_db'] 
collection = db['students'] 

@app.route('/')
def home():
    # Fetch all student documents from the MongoDB collection and convert to a list
    all_students = list(collection.find())
    return render_template('index.html', students=all_students)

@app.route('/register', methods=['POST'])
@app.route('/student/register', methods=['POST'])
def register_student():
    student_data = {
        "name": request.form['studentName'],
        "email": request.form['studentEmail'],
        "phone": request.form.get('studentPhone'),
        "department": request.form['studentDepartment'],
        "gender": request.form.get('studentGender', 'Not specified'),
        "skills": request.form.getlist('skills')
    }
    
    # 1. Insert the record straight into MongoDB
    collection.insert_one(student_data)
    
    # 2. SAFEGUARD: Remove the raw MongoDB ObjectId metadata so it doesn't cause problems in the HTML template
    student_data.pop('_id', None)
    
    # 3. Render the success page passing our clean database record
    return render_template('success.html', data=student_data)

if __name__ == "__main__":
    app.run(debug=True)