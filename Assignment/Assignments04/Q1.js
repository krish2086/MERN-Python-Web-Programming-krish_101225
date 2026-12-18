
// Q1. Student Object and JSON Handling

let student = {
    studentId: 101,
    fullName: "Krish Kothari",
    email: "krish@gmail.com",
    course: "MERN Stack",
    marks: [75, 82, 90, 68]
};

// Convert object into JSON string
let jsonString = JSON.stringify(student);

console.log("JSON String:");
console.log(jsonString);

// Convert JSON string back into JavaScript object
let studentObject = JSON.parse(jsonString);

console.log("JavaScript Object:");
console.log(studentObject);
