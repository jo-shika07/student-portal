from pymongo import MongoClient #pymongo driver
client = MongoClient('mongodb://localhost:27017/') #create a connection to the MongoDB server
#Create database    
db= client['student_db']
for student in db.students.find():
    print(student)