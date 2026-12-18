
// ==========================================
// ASSIGNMENT 6
// STUDENT MANAGEMENT SYSTEM USING JAVASCRIPT
// ==========================================


// Student Records
const students = [
    {
        id: 1,
        name: "Rahul Patil",
        email: "rahul@gmail.com",
        course: "MERN Stack",
        marks: 85,
        city: "Pune",
        isActive: true
    },
    {
        id: 2,
        name: "Priya Sharma",
        email: "priya@gmail.com",
        course: "Java",
        marks: 92,
        city: "Mumbai",
        isActive: true
    },
    {
        id: 3,
        name: "Amit Deshmukh",
        email: "amit@gmail.com",
        course: "Python",
        marks: 68,
        city: "Pune",
        isActive: false
    },
    {
        id: 4,
        name: "Sneha Joshi",
        email: "sneha@gmail.com",
        course: "MERN Stack",
        marks: 75,
        city: "Nashik",
        isActive: true
    },
    {
        id: 5,
        name: "Rohan Shinde",
        email: "rohan@gmail.com",
        course: "Java",
        marks: 55,
        city: "Mumbai",
        isActive: true
    },
    {
        id: 6,
        name: "Neha Pawar",
        email: "neha@gmail.com",
        course: "Python",
        marks: 88,
        city: "Pune",
        isActive: true
    }
];


// ==========================================
// Q1. DISPLAY ALL STUDENT RECORDS
// ==========================================

console.log("\n========== Q1. ALL STUDENT RECORDS ==========");

students.forEach(student => {
    console.log(student);
});


// ==========================================
// Q2. DISPLAY NAME, EMAIL AND COURSE USING map()
// ==========================================

console.log("\n========== Q2. STUDENT DETAILS ==========");

const studentDetails = students.map(student => {
    return {
        name: student.name,
        email: student.email,
        course: student.course
    };
});

console.log(studentDetails);


// ==========================================
// Q3. DISPLAY MERN STACK STUDENTS USING filter()
// ==========================================

console.log("\n========== Q3. MERN STACK STUDENTS ==========");

const mernStudents = students.filter(student => {
    return student.course === "MERN Stack";
});

console.log(mernStudents);


// ==========================================
// Q4. DISPLAY STUDENTS WHO SCORED ABOVE 75
// ==========================================

console.log("\n========== Q4. STUDENTS ABOVE 75 MARKS ==========");

const topStudents = students.filter(student => {
    return student.marks > 75;
});

console.log(topStudents);


// ==========================================
// Q5. FIND STUDENT WHOSE ID IS 3
// ==========================================

console.log("\n========== Q5. FIND STUDENT BY ID ==========");

const foundStudent = students.find(student => {
    return student.id === 3;
});

console.log(foundStudent);


// ==========================================
// Q6. SORT STUDENTS BY MARKS IN DESCENDING ORDER
// ==========================================

console.log("\n========== Q6. SORT STUDENTS BY MARKS ==========");

const sortedStudents = [...students].sort((a, b) => {
    return b.marks - a.marks;
});

console.log(sortedStudents);


// ==========================================
// Q7. DISPLAY STUDENT NAMES IN UPPERCASE
// ==========================================

console.log("\n========== Q7. UPPERCASE STUDENT NAMES ==========");

const uppercaseNames = students.map(student => {
    return student.name.toUpperCase();
});

console.log(uppercaseNames);


// ==========================================
// END OF ASSIGNMENT 6
// ==========================================

console.log("\n========== ASSIGNMENT 6 COMPLETED ==========");
