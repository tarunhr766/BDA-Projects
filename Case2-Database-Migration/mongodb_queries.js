use student_migration

db.students.drop()

db.students.createIndex({ id: 1 }, { unique: true })

db.students.insertMany([
  { id: 1, name: "Tarun", department: "CSE", semester: 7, age: 21 },
  { id: 2, name: "Rahul", department: "ISE", semester: 7, age: 21 },
  { id: 3, name: "Pramod", department: "CSE", semester: 7, age: 22 },
  { id: 4, name: "Kiran", department: "ECE", semester: 6, age: 20 },
  { id: 5, name: "Arun", department: "CSE", semester: 5, age: 20 },
  { id: 6, name: "Suresh", department: "ME", semester: 7, age: 22 }
])

print("ALL STUDENTS")
db.students.find().sort({ id: 1 }).forEach(printjson)

print("CSE STUDENTS")
db.students.find({ department: "CSE" }).forEach(printjson)

print("STUDENTS SORTED BY AGE")
db.students.find().sort({ age: -1 }).forEach(printjson)

print("UPDATE STUDENT")
db.students.updateOne({ id: 1 }, { $set: { semester: 8 } })

print("VERIFY UPDATE")
printjson(db.students.findOne({ id: 1 }))

print("DELETE STUDENT")
db.students.deleteOne({ id: 6 })

print("FINAL STUDENT COUNT")
print(db.students.countDocuments())
