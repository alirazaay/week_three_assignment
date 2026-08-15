// ? map()  it is used to iterate over an array and return a new array with the results of calling a
//  ? provided function on every element in the calling array. 
let nums = [1, 2, 3, 4, 5];
let square = nums.map(n=>n*n);   
console.log(square); // Output: [1, 4, 9, 16, 25]
// ! So it returns a new array with the squares of the original numbers.

// ! Now filter()  it is used to create a new array with all elements that pass the test implemented by the provided function.
let evenNums = nums.filter(n=>n%2===0);
console.log(evenNums); // Output: [2, 4]
// ! So it returns a new array with only the even numbers from the original array.

// ! Now reduce()  it is used to apply a function against an accumulator and each element in the array (from left to right) to reduce it
//  to a single value.
let sum = nums.reduce((accumulator, currentValue) => accumulator + currentValue, 0);
console.log(sum); // Output: 15
// ! So it returns the sum of all the numbers in the original array.

// ! Now find()  it is used to return the value of the first element in the array that satisfies the provided testing function.
//  Otherwise, it returns undefined.
let firstEven = nums.find(n=>n%2===0);
console.log(firstEven); // Output: 2
// ! So it returns the first even number from the original array.

// ! Now findIndex()  it is used to return the index of the first element in the array that satisfies the provided testing function. 
// Otherwise, it returns -1.
let firstEvenIndex = nums.findIndex(n=>n%2===0);
console.log(firstEvenIndex); // Output: 1
// ! So it returns the index of the first even number from the original array.

// ! Now some()  it is used to test whether at least one element in the array passes the test implemented by the provided function. 
// It returns a Boolean value.
let hasEven = nums.some(n=>n%2===0);
console.log(hasEven); // Output: true
// ! So it returns true because there is at least one even number in the original array.

// ! Now every()  it is used to test whether all elements in the array pass the test implemented by the provided function. 
// It returns a Boolean value.
let allEven = nums.every(n=>n%2===0);
console.log(allEven); // Output: false
// ! So it returns false because not all numbers in the original array are even.

// ! Now sort()  it is used to sort the elements of an array in place and returns the sorted array. 
// The default sort order is ascending, built upon converting the elements into strings, then comparing
//  their sequences of UTF-16 code units values.
let sortedNums = nums.sort((a, b) => a - b);
console.log(sortedNums); // Output: [1, 2, 3, 4, 5]
// ! So it returns the original array sorted in ascending order.