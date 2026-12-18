
// Q3. Marks Processing Using Array Methods

let marks = [35, 67, 82, 49, 90, 58];

// Create a new array of passed students
let passedMarks = marks.filter(mark => mark >= 50);
console.log("Passed Marks:", passedMarks);

// Convert marks into percentage format
let percentageMarks = marks.map(mark => mark + "%");
console.log("Percentage Marks:", percentageMarks);

// Check whether any student scored above 85
let result = marks.some(mark => mark > 85);
console.log("Any Student Scored Above 85:", result);
