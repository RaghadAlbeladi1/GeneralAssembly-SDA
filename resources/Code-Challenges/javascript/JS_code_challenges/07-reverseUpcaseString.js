/*-----------------------------------------------------------------
Challenge: 07-reverseUpcaseString
Difficulty: Basic
Prompt:
- Write a function called reverseUpcaseString that accepts a single string argument, then returns the string with its characters in reverse order and converts all characters to uppercase.
Examples:
reverseUpcaseString("SEI Rocks!"); //=> "!SKCOR IES"
-----------------------------------------------------------------*/
// Your solution for 07-reverseUpcaseString here:
export function reverseUpcaseString(str) {
    //first upper the spirrited the letters
  const upper = str.toUpperCase();
  const arr = upper.split("");
//second make letters start from end using aaray function  
  const reversed = arr.reverse();
//arangment together at the end
  const result = reversed.join("");

  return result;
}//print the word from end in oppisite letter
console.log(reverseUpcaseString("SEI Rocks!"));