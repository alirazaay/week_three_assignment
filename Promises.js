// let promise = new Promise((resolve, reject) => {
//   console.log("I am a promise");
//   reject("some error occurred");
// });

// function getData(dataId, getNextData) {
//   return new Promise((resolve, reject) => {
//     setTimeout(() => {
//       console.log("data", dataId);
//       resolve("success");
//       if (getNextData) {
//         getNextData();
//       }
//     }, 5000);
//   });
// }

// !real practical example of promise of companies
// const getPromise = () => {
//   return new Promise((resolve, reject) => {
//     console.log("I am a promise");
//     resolve("success");
//   });
// };

// let promise = getPromise();
// promise.then((res) => {
//   console.log("promise fulfilled", res);
// });

// promise.catch((err) => {
//   console.log("rejected", err);
// });

// !Promise chaining
function asyncFunc1() {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      console.log("data1");
      resolve("success");
    }, 4000);
  });
}
function asyncFunc2() {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      console.log("data2");
      resolve("success");
    }, 6000);
  });
}

// console.log("fetching data1 .... ");
// let p1 = asyncFunc1();
// p1.then((res) => {
//   console.log(res);
//   console.log("fetching data2 .... ");
//   let p2 = asyncFunc2();
//   p2.then((res) => {
//     console.log(res);
//   });
// });

// !another way to write above (then) syntax

// console.log("fetching data1 .... ");
// asyncFunc1().then((res) => {
//   console.log(res);
//   console.log("fetching data2 .... ");
//   asyncFunc2().then((res) => {
//     console.log(res);
//   });
// });

// !now chaining real promises
console.log("fetching data1 .... ");
asyncFunc1()
  .then((res) => {
    console.log(res);
    console.log("fetching data2 .... ");
    return asyncFunc2();
  })
  .then((res) => {
    console.log(res);
  });
