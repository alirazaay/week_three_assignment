// ! for in and of loop usage
const fruits = ["apple", "banana"];
const obj = { a: 1, b: 2 };
// for in loops for object keys (or array indexes)
for (const key in obj) {
  console.log(key); // "a", "b"
}

// for of loops for object values (or array values)
for (const value of fruits) {
  console.log(value); // "apple", "banana"
}

// ! for each loop usage
const numbers = [1, 2, 3];
numbers.forEach((number) => {
  console.log(number); // 1, 2, 3
});
