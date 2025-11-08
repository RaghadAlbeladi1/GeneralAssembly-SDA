const pokemon = require('./data.js');

const game = {
  party: [],
  gyms: [
    { location: "Pewter City", completed: false, difficulty: 1 },
    { location: "Cerulean City", completed: false, difficulty: 2 },
    { location: "Vermilion City", completed: false, difficulty: 3 },
    { location: "Celadon City", completed: false, difficulty: 4 },
    { location: "Fuchsia City", completed: false, difficulty: 5 },
    { location: "Saffron City", completed: false, difficulty: 6 },
    { location: "Cinnabar Island", completed: false, difficulty: 7 },
    { location: "Viridian City", completed: false, difficulty: 8 },
  ],
  items: [
    { name: "potion", quantity: 4 },
    { name: "pokeball", quantity: 8 },
    { name: "rare candy", quantity: 99 },
  ],
}

//Exersise 1-2//(copy and past command)/
console.dir(pokemon, { maxArrayLength: null }, "line23");
console.log(pokemon[58].name, "line24");
console.log(game, "line25");

/*Exercise 3  1. Add a new property to the `game` object. Let's call it "difficulty".
2. Choose a value for "difficulty" that you think fits the game. Ex: "Easy", "Med" or "Hard". How would you assign it?
Solve Exercise 3 here:*/
game.difficulty = "Easy";
console.log("difficulty:", game.difficulty, "line31");

/*Exercise 4  1. Select a starter Pokémon from the `pokemon` array. Remember, a starter Pokémon's `starter` property is true.
2. Add this Pokémon to the `game.party` array. Which array method will you use to add them?
Solve Exercise 4 here:*/
const starters = pokemon.filter(pokemon => pokemon.starter === true);
console.log("starters (number - name):", starters.map(pokemon => `${pokemon.number} - ${pokemon.name}`), "line37");
const chosenNumber = 4;
const starter = starters.find(pokemon => pokemon.number === chosenNumber);
console.log("picked:", starter.name, "line40");
game.party.push(starter);
console.log("party now:", game.party.map(pokemon => pokemon.name), "line42");


/*Exercise 5  1. Choose three more Pokémon from the `pokemon` array and add them to your party.
2. Consider different attributes like 'type' or 'HP' for your selection. Which array method will you use to add them?
Solve Exercise 5 here:*/
function chooseType(type) {
  return pokemon.find(pokemon => pokemon.type === type && !game.party.some(g => g.number === pokemon.number));
}
const add1 = chooseType('ice');
const add2 = chooseType('fire');
const add3 = chooseType('water');

if (add1) game.party.push(add1);
if (add2) game.party.push(add2);
if (add3) game.party.push(add3);
console.log("party now:", game.party.map(pokemon => `${pokemon.number} - ${pokemon.name} (${pokemon.type})`), "line58");

/*Exercise 6 1. Set the `completed` property to true for gyms with a difficulty below 3.
2. Think about how you'd loop through the `gyms` array to check and update the `completed` property.
Solve Exercise 6 here:*/   //sollllve it
let statusKey6 = 'completed';
if (
  game.gyms.length > 0 &&
  !('completed' in game.gyms[0]) &&
  ('complete' in game.gyms[0])
) {
  statusKey6 = 'complete';
}
game.gyms.forEach(function (gym) {
  if (gym.difficulty < 3) {
    gym[statusKey6] = true;
  }
});
game.gyms.forEach(function (g, i) {
  const name = g.name || g.city || g.location;
  console.log("line77", `[${i}] ${name} -> ${g[statusKey6]}`);
});

/*Exercise 7   1. Evolve the starter Pokémon you added to your party earlier. Each starter Pokémon evolves into a specific one.
2. How would you replace the current starter Pokémon in your party with its evolved form?
Hint: 
  - Pokemon 1: Bulbasaur evolves into Pokemon 2: Ivysaur
  - Pokemon 4: Charmander evolves into Pokemon 5: Charmeleon
  - Pokemon 7: Squirtle evolves into Pokemon 8: Wartortle
  - Pokemon 25: Pikachu evolves into Pokemon 26: Raichu
More Hints: The existing starter Pokemon will be *replaced* in your party with the Pokemon it evolved into. When working with an array of objects, the splice() array method is ideal for replacing one element with another. 
Solve Exercise 7 here:*/
const evolutions = { 1: 2, 4: 5, 7: 8, 25: 26 };
const starterIdx = game.party.findIndex(pokemon => evolutions[pokemon.number]);

if (starterIdx !== -1) {
  const evolvedNum = evolutions[game.party[starterIdx].number];
  const evolved = pokemon.find(pokemon => pokemon.number === evolvedNum);
  if (evolved) game.party.splice(starterIdx, 1, evolved);
}

console.log("line99", game.party.map(pokemon => `${pokemon.number} - ${pokemon.name}`));

/* Exercise 8   1. Print the name of each Pokémon in your party.
2. Consider using a loop or an array method to access each Pokémon's name.
Solve Exercise 8 here:  */
// EX8 (باستخدام map)
const names = game.party.map(pokemon => pokemon.name);
console.log("line106", names);


/* Exercise 9  1. Can you print out all the starter Pokémon from the `pokemon` array?
2. Think about how you can identify a starter Pokémon and then log their names.
Solve Exercise 9 here: */
// filter + map  function to solve this 
const startersList = pokemon.filter(pokemon => pokemon.starter === true);
console.log("line114", startersList.map(pokemon => pokemon.name));



/*Exercise 10 Create a method called `catchPokemon` and add it to the `game` object. You should not need to edit the original game object directly. This method should:
  - Accept an object as a parameter called `pokemonObj`
  - Add the `pokemonObj` to the `game.party` array.
  - not return anything
After writing this method, call it and pass in a Pokemon object of your choice from the `pokemon` data to catch it.
Solve Exercise 10 here:*/
game.catchPokemon = function (pokemonObj) {
  this.party.push(pokemonObj);
};

/* Exercise 11   1. Copy the `catchPokemon` method that you just wrote above, and paste it below. Modify it so that it also decreases the number of pokeballs in your inventory each time you catch a Pokémon.
2. How will you find and update the quantity of pokeballs in the `game.items` array?
Tips:For this exercise, it's okay to have a negative number of pokeballs.
After updating the method, call it and pass in a Pokemon object of your choice from the `pokemon` data to catch it.
Also, log the `game.items` array to confirm that the pokeball quantity is being decremented.
Solve Exercise 11 here:*/
game.catchPokemonWithBall = function (pokemonObj) {
  this.party.push(pokemonObj);
  const ball = this.items.find(item => item.name === "pokeball");
  if (ball) ball.quantity -= 1;
};


/*Exercise 12 1. Similar to Exercise 6, now complete gyms with a difficulty below 6. How will you approach this?
 (change the value of `complete` in the qualifying objects from false to true).
Solve Exercise 12 here:*/                 //solvvvvve it 
let statusKey12 = 'completed';
if (
  game.gyms.length > 0 && !('completed' in game.gyms[0]) && ('complete' in game.gyms[0])) {
  statusKey12 = 'complete';
}

game.gyms.forEach(function (gym) {
  if (gym.difficulty < 6) {
    gym[statusKey12] = true;
  }
});

game.gyms.forEach(function (g, i) {
  const name = g.name || g.city || g.location;
  console.log("line147", `[${i}] ${name} -> ${g[statusKey12]}`);
});



/*Exercise 13 1. Create a `gymStatus` method in `game` to tally completed and incomplete gyms.
2. How will you iterate through the `gyms` array and update the tally? Remember to log the final tally.
This method should:
  - Not accept any arguments.
  - Initially create a constant `gymTally`, which is an object that has two 
    properties: `completed` and `incomplete`, both of which are initially set to 0.
  - Iterate through the objects in the `game.gyms` array and update the 
    properties on `gymTally` as follows: 
    - `completed` should count how many gyms in the array have a value of `true` 
      for their `completed` property. 
    - `incomplete` should count how many gyms in the array have a value of 
      `false` for their `completed` property.
  - Log the value of `gymTally`.
  - The method should not return anything.
For example, if five gym objects have a value of `true` on their `completed` property and three gym objects have a value of `false` on their `completed` property, the logged value would be: `{ completed: 5, incomplete: 3 }`.
Solve Exercise 13 here:*/
game.gymStatus = function () {
  let key = 'completed';
  if (this.gyms.length && !('completed' in this.gyms[0]) && ('complete' in this.gyms[0])) {
    key = 'complete';
  }

  const tally = { completed: 0, incomplete: 0 };
  this.gyms.forEach(gym => gym[key] ? tally.completed++ : tally.incomplete++);
  console.log("EX13:", tally);
};
game.gymStatus();

/*Exercise 14   1. Add a `partyCount` method to `game` that counts the number of Pokémon in your party.
This method should:
  - Not accept any arguments.
  - Count the number of Pokemon in the party.
  - return the found number of Pokemon in the party.
Solve Exercise 14 here:*/
game.partyCount = function () {
  return game.party.length;
};
console.log(game.partyCount(), "line200");


/*Exercise 15    1. Now, complete gyms with a difficulty below 8. Reflect on how this is similar to or different from the previous gym exercises.
(change the value of `complete` in the qualifying objects from false to true).
Solve Exercise 15 here:*/
let statusKey15 = 'completed';
if (game.gyms.length && !('completed' in game.gyms[0]) && ('complete' in game.gyms[0])) {
  statusKey15 = 'complete';
}

game.gyms.forEach(gym => {
  if (gym.difficulty < 8) gym[statusKey15] = true;
});

game.gyms.forEach((gym, i) => {
  const name = gym.name || gym.city || gym.location;
  console.log("line217",`[${i}] ${name} -> ${gym[statusKey15]}`);
});


/*Exercise 16     1. Log the entire `game` object to the console. Take a moment to review the changes you've made throughout the exercises.
Solve Exercise 16 here:*/
console.dir(game, { depth: null });
console.log("line224", JSON.stringify(game, null, 2));
