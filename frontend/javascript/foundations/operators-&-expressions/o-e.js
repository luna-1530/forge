//Modulus 
console.log(10 % 6);

//Incrementing 
let x = 5;
x ++ ; 
let z = x;
console.log(z);

//Decrementing
let a = 5;
a -- ; 
let b = a;
console.log(b);

//Exponentiation
let c = 5;
let o = c ** 2;
console.log(o);
/*OR*/
let l = 5;
let p = Math.pow(l, 2);
console.log(p);

//Operator Precedence 
let d = 100 + 50 * 3;
console.log(d);

//Spread Operator
let text = "12345";

let min = Math.min(...text);
let max = Math.max(...text);

console.log(`Minimum is: ${min} 
Maximum is: ${max}`);

//Logic operator
/*And*/
let age = 19;
let hasID = true;
console.log(age >= 18 && hasID === true);

/*Or*/
let hasCash = false;
let hasTransfer = true;
console.log(hasCash || hasTransfer);

/*Not*/
let isLoggedin = false;
console.log(!isLoggedin);
