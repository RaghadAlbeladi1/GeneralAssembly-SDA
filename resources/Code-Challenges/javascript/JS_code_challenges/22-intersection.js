/*-----------------------------------------------------------------
Challenge: 22-intersection
Difficulty: Intermediate
Prompt:
- Write a function named intersection that accepts two arguments which are both arrays.  The array arguments may contain any mixture of strings, numbers and/or booleans - but no reference types, i.e., objects.
- The function should return a new array containing all elements in common, including repeating element values.
- The ordering of the elements in the returned is not important.
- If there are no elements in the arrays in common,  the intersection function should return an empty array.
- The function should not mutate (change) either argument.
Examples:
intersection(['a', 1], []) //=> []
intersection(['a', 1], [true, 'a', 15]) //=> ['a']
intersection([1, 'a', true, 1, 1], [true, 1, 'b', 1]) //=> [1, true, 1]
-----------------------------------------------------------------*/
// Your solution for 22-intersection here:
export function intersection(a1, a2) {
  const counts = Object.create(null);
  for (let i = 0; i < a2.length; i++) {
    const v = a2[i];
    counts[v] = (counts[v] || 0) + 1;
  }
  const out = [];
  for (let i = 0; i < a1.length; i++) {
    const v = a1[i];
    if (counts[v] > 0) {
      out.push(v);
      counts[v]--;
    }
  }
  return out;
}
console.log(intersection(['a', 1], []));
console.log(intersection(['a', 1], [true, 'a', 15]));
console.log(intersection([1, 'a', true, 1, 1], [true, 1, 'b', 1]));

