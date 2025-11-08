//When you return, please do this code challenge://
//const scores = [60, 70, 80, 90]//
//• Print how many scores are in the array.//
//• Print the first score.//
//• Print the last score.//
//• Add 25 to the end of the array.//
//• Add 3 to the beginning of the array.//
//• Print the updated array.//
//• Remove the last score and print it.//
//• Remove the first score and print it.//
//• Print the updated array.//
//• Use .map() to create a new array called •doubleScores where each score is doubled.//
//• Print doubleScores.//
//We will do this until 1:40 and start learning about Objects! 🥳//
//                       EXCERCISE1                          //
const scores = [60, 70, 80, 90];
//Print how many scores are in the array//
console.log("Length:", scores.length); 
//Print the first score//
console.log("First score:", scores[0]); 
//Print the last score//
console.log("Last score:", scores[3]);
//Add 25 to the end of the array//
scores.push(25);
//Add 3 to the beginning of the array//
scores.unshift(3);
//Print the updated array//
console.log("Updated array:", scores);
//Remove the last score and print it//
let lastRemoved = scores.pop();
console.log("Removed last:", lastRemoved);
//Remove the first score and print it//
let firstRemoved = scores.shift();
console.log("Removed first:", firstRemoved);
//Print the updated array//
console.log("Updated array:", scores);
//Use.map() to create doubleScores//
const doubleScores = scores.map(num => num * 2);
//Print doubleScores//
console.log("Double Scores:", doubleScores);


/////*****************************************************************************/////
//                       EXCERCISE2                          //
// • build an object that can:
// ••1 Add a name property with your own name as a string.
// •• 2Add an age property with a number.
// ••3 Add a grades property with an array of numbers (at least 3 values).
// •• 4Print the student’s name.
// ••5 Print the student’s first grade from the array.
// •• 6Increase the student’s age by 1.
// •• 7Add a new grade to the grades array.
// •• 8Add a method called getAverage that returns the average of the student’s grades.              •• Call the method and print the result.
// •• 9Add a property isPassing that is true if the student’s average grade is 10 or higher

//1-2-3//
const students = {
    name: "Raghad",
    age: 25,
    grades: [90, 95, 100],} 
//4-5//
console.log(students.name);        
console.log(students.grades[0]);  
//6
const student = {
    name: "Raghad",
    age: 25,
    grades: [90, 95, 100], 
    myBirthday() {
    this.age += 1;
    }
}; 
student.myBirthday();
console.log(student.age); 
//7
const studentsss = {
    name: "Raghad",
    age: 25,
    grades: [90, 95, 100],}
studentsss.grades.push(85);
console.log(studentsss.grades);
//8 -9 
const studentav = {
    name: "Raghad",
    age: 25,
    grades: [90, 95, 100],
getAverage() {
        let sum = 0;
        for (let i = 0; i < this.grades.length; i++) {
            sum += this.grades[i];
        }
        return sum / this.grades.length;
    }
};const avg = studentav.getAverage();
console.log(avg); 
studentav.isPassing = avg >= 95;
console.log(studentav.isPassing); 
//



 