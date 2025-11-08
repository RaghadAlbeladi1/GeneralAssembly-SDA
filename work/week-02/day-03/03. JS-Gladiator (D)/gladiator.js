class Gladiator {
  constructor(name, weapon) {
    this.name = name;
    this.weapon = weapon; 
  }
}

class Arena {
  constructor(name) {
    this.name = name.charAt(0).toUpperCase() + name.slice(1);
    this.gladiators = [];
  }
  addGladiator(gladiator) {
    if (this.gladiators.length < 2) {
      this.gladiators.push(gladiator);
    }
  }

  play() {
    if (this.gladiators.length < 2) {
      console.log("no game: need 2 gladiators");
      return false;
    }

    const [g1, g2] = this.gladiators;
    const player= { Trident: 'Spear', Spear: 'Club', Club: 'Trident' };
    const sameWeapon = g1.weapon === g2.weapon;
    const g1playerg2 = player[g1.weapon] === g2.weapon;
    const g2playerg1 = player[g2.weapon] === g1.weapon;

    if (sameWeapon) {
      this.gladiators = [];
      return false;}

    if (g1playerg2) {
      this.gladiators = [g1];
      return true;}

    if (g2playerg1) {
      this.gladiators = [g2];
      return true;
}
    return false;
  }
}



