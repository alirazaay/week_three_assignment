// function api(a) {
//   return new Promise((resolve, reject) => {
//     setTimeout(() => {
//       console.log("weather data", a);
//       resolve(200);
//     }, 2000);
//   });
// }
// async function getWeatherData() {
//   await api(1); // 1st call
//   await api(2); // 2nd call
// }
// getWeatherData();

// !Advanced Example of Async Await

function getData(dataId) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      console.log("data", dataId);
      resolve("success");
    }, 5000);
  });
}
async function getAllData() {
  console.log("fetching data 1 .... ");
  await getData(1);
  console.log("fetching data 2 .... ");
  await getData(2);
  console.log("fetching data 3 .... ");
  await getData(3);
  console.log("fetching data 4 .... ");
  await getData(4);
}

getAllData();

