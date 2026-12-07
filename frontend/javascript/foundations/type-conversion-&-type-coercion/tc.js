//Number
// let age = "19";
// let convertedAge = Number(age);
// console.log(convertedAge);
// console.log(typeof convertedAge);
// /*NaN*/
// let result = Number("Luna");
// console.log(result);

//Type coercion
console.log("20" + 15);
console.log("20" - 15);
console.log("20" * 15);
console.log("20" / 15);

//parseInt()
console.log(parseInt("25"));
console.log(parseInt("25.89"));

//parseFloat()
console.log(parseFloat("25.89"));
console.log(parseFloat("12.5kg"));

//Assignment 
//Number()
let age = "19";
let score = "85.5";
let invalidNumber = "Cynthia";

console.log(Number(age));
console.log(Number(score));
console.log(typeof Number(age));
console.log(typeof Number(score));
console.log(Number(invalidNumber));

//String()
let cgpa = 3.47;
let isStudent = true;
let balance = 5000;

console.log(String(cgpa), String(isStudent), String(balance));
console.log(typeof String(cgpa), typeof String(isStudent), typeof String(balance));

//Boolean()
console.log(Boolean(0), Boolean(1), Boolean(""), Boolean("Hello"), Boolean("false"), Boolean(null), Boolean(undefined));

//Type coercion
console.log("20" + 15);
console.log("20" - 15);
console.log("20" * 15);
console.log("20" / 15);
console.log(true + 9);
console.log(false + 9);

//Real-world application
let itemPrice = "2500";
let quantity = "3";
let convertedItemPrice = Number(itemPrice);
let convertedQuantity = Number(quantity);
const totalCost = convertedItemPrice * convertedQuantity;
console.log(totalCost);
console.log(String(totalCost));
console.log(typeof totalCost);



