// !ES6 Template Literal
let name = "Ali";
let age = 22;

console.log(`My name is ${name} and I am ${age} years old.`);

// ! newway of new line
console.log(`
Hello //! output: Hello
World //!         World
`);
 
// ! Arrow Function
const greet = () => {
    console.log("Hello");
};

// ! Classes
class Student{

    constructor(name, age){

        this.name = name;
        this.age = age;

    }

}

const s1 = new Student("Ali",22);

console.log(s1);

// ! With destructuring

const {name,age}=student;

console.log(name);

console.log(age);

// ! Array destructuring

const [first,second]=colors;

console.log(first);

// !The Rest operator collects multiple values into one array.


function sum(...numbers){

console.log(numbers);

}

sum(10,20,30,40);    // Output [10,20,30,40]
// !Practical Example of rest operator with reduce() method to sum all the numbers in an array.
function add(...numbers){

return numbers.reduce((sum,num)=>sum+num,0);

}

console.log(add(1,2,3,4));


// !Spread does the opposite of Rest.

// Instead of collecting values, it expands them.

// Array

const numbers=[10,20,30];

console.log(...numbers);

// Output

// 10 20 30
// Copy Array
const arr1=[1,2,3];

const arr2=[...arr1];

// Both arrays contain the same values, but are separate copies.

// Merge Arrays
const a=[1,2];

const b=[3,4];

const c=[...a,...b];

console.log(c);

const s = [1,2,3,4,5];
s.splice(0,3,34,56,78,89);
console.log(s);
// Output: [34, 56, 78, 89, 4, 5]
