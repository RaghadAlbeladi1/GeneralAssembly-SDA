class Car {

    color;
    speed;
    price;
    constructor(color,speed,price) {
        this.color = color;
        this.speed = speed;
        this.price = price  - 100;


        

        }
};

let car = new Car('red','200','8000');
    let car1 = new Car('red','300','8000');
    let car2 = new Car('red','400','7500');
    let car3 = new Car('red','500','7000');
    let car4 = new Car('red','600','9000');
   
console.log(car)