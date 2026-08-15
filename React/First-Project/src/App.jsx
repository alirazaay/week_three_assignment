import { useState } from "react";
import { useSelector, useDispatch } from "react-redux";
import { increment, decrement } from "./Redux/counter/counterSlice";
function App() {
  const count = useSelector((state) => state.counter.value);
  const dispatch = useDispatch();
  return 
  <>
  <div>{count}</div>;
  <button onClick={() => dispatch(increment())}>Increment</button>
  <button onClick={() => dispatch(decrement())}>Decrement</button>
  </>
}

export default App;
