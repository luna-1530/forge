// Find the largest of four numbers
const shoppingBasket = {
    coke: 12,
    bread: 4, 
    parfait: 6, 
    cupcake: 10
};
let quantity = [
    shoppingBasket.coke,
    shoppingBasket.bread,
    shoppingBasket.parfait,
    shoppingBasket.cupcake
];
console.log(Math.max(...quantity));

// Generate a random integer between 1 and 6
const randomValue = Math.floor(Math.random() * 6) + 1;
console.log(randomValue);

// Check whether a value is an integer and finite
console.log(Number.isInteger(373.86));
console.log(Number.isFinite(4647.97));
console.log(Number.isInteger(367));
console.log(Number.isFinite(764));
console.log(Number.isFinite(-Infinity));

// Investigate 0.1 + 0.2 and explain why decimal precision matters
console.log(0.1 + 0.2); //i'm not really getting thissss

// Round 7.456 to two decimal places
console.log((7.456).toFixed(2));

