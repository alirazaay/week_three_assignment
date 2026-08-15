// ! setTimeout(function,time)
// setTimeout(() => {
//     console.log("This is a callback function executed after 2 seconds.");
// }, 2000);

// !Callback Implementation
// function sum(a, b) {
// console. log(a + b);
// }
// function calculator(a, b, sumCallback) {
// sumCallback(a, b);
// }
// calculator(1, 2, sum)

// !Callback Hell Example
// function getData(dataId, getNextData) {

//   setTimeout(() => {
//     console.log("data", dataId);
//     if (getNextData) {
//       getNextData();
//     }
//   }, 2000);
// }
// getData(1, () => {
//   console.log("getting data2 .... ");
//   getData(2, () => {
//     console.log("etting data3 .... ");
//     getData(3, () => {
//       console.log("getting data4 .... ");
//       getData(4);
//     });
//   });
// });
