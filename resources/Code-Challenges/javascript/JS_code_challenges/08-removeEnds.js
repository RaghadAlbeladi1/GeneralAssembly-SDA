 /*-----------------------------------------------------------------
Challenge: 08-removeEnds
Difficulty: Basic
Prompt:
- Write a function called removeEnds that accepts a single string argument, then returns the a string with the first and last characters removed.
- If the length of the string argument is less than 3, return an empty string.
Examples:
removeEnds('SEI Rocks!'); //=> "EI Rocks"
removeEnds('a'); //=> "" (empty string)
-----------------------------------------------------------------*/
// Your solution for 08-removeEnds here:

export function removeEnds(str) {
  // word length less < 3
  if (str.length < 3) {
    return "";
  }

  //remove  first and last letters with slice
  const result = str.slice(1, -1);

  //return  word
  return result;
}

//print with console
console.log(removeEnds("SEI Rocks!")); 
console.log(removeEnds("a"));          
