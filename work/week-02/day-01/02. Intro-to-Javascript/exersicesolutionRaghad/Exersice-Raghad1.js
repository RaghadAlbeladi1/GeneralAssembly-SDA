// Q1:prints the numbers from 1 to 100-->for loop its ok from zero? i=0?//
// For multiples of 3, print "Fizz"
// For multiples of 5, print "Buzz"
//For numbers which are multiples of both 3 and 5, print "FizzBuzz"//
//for (let i = 1; i <= 100; i++) {
if (i % 3 === 0 && i % 5 === 0) {  //should be in the forst WHY?//
    console.log("FizzBuzz");
} else if (i % 3 === 0) {
    console.log("Fizz");
} else if (i % 5 === 0) {
    console.log("Buzz");
} else {
    console.log(i);
}

//with mr.Devilne//
//for (let i = 0; i <= 100; i++) {
    //console.log(i / 5);}//
