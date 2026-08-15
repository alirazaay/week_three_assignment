import { useState } from "react";

function useCounter() {
  const [count, setCount] = useState(0);

  function increment() {
    setCount(count + 1);
  }

  return {
    count,

    increment,
  };
}
function App() {
  const {
    count,

    increment,
  } = useCounter();

  return (
    <>
      <h1>{count}</h1>

      <button onClick={increment}>+</button>
    </>
  );
}
