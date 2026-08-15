
// ```

// ---



// ---


// ```

// ---

// # 4. Reducer Hook (`useReducer`)

// Used for **complex state management**.

// ```jsx
// import { useReducer } from "react";

// // Reducer function
// function reducer(state, action) {
//   switch (action.type) {
//     case "increment":
//       return state + 1;

//     case "decrement":
//       return state - 1;

//     default:
//       return state;
//   }
// }

// function Counter() {

//   // state = current state
//   // dispatch = send action to reducer
//   const [state, dispatch] = useReducer(reducer, 0);

//   return (
//     <div>

//       <h2>{state}</h2>

//       <button
//         onClick={() => dispatch({ type: "increment" })}
//       >
//         +
//       </button>

//       <button
//         onClick={() => dispatch({ type: "decrement" })}
//       >
//         -
//       </button>

//     </div>
//   );
// }

// export default Counter;
// ```

// ---

// # 5. Ref Hook (`useRef`)

// Used to access DOM elements or store values without re-rendering.

// ```jsx
// import { useRef } from "react";

// function Example() {

//   // Create reference
//   const inputRef = useRef();

//   // Focus input
//   const handleClick = () => {
//     inputRef.current.focus();
//   };

//   return (
//     <div>

//       {/* Connect ref to input */}
//       <input ref={inputRef} type="text" />

//       <button onClick={handleClick}>
//         Focus Input
//       </button>

//     </div>
//   );
// }

// export default Example;
// ```

// ---

// ### Store Value Without Re-render

// ```jsx
// import { useRef } from "react";

// function Example() {

//   // This value won't cause re-render
//   const count = useRef(0);

//   function increase() {
//     count.current++;
//     console.log(count.current);
//   }

//   return (
//     <button onClick={increase}>
//       Click
//     </button>
//   );
// }

// export default Example;
// ```

// ---

// # 6. useReducer with useContext

// This is React's built-in alternative to Redux.

// ## Step 1: Create Context

// ```jsx
// import { createContext } from "react";

// export const CounterContext = createContext();
// ```

// ---

// ## Step 2: Create Reducer

// ```jsx
// // reducer.js

// export function reducer(state, action) {

//   switch (action.type) {

//     case "increment":
//       return { count: state.count + 1 };

//     case "decrement":
//       return { count: state.count - 1 };

//     default:
//       return state;
//   }
// }
// ```

// ---

// ## Step 3: Provider

// ```jsx
// import { useReducer } from "react";
// import { CounterContext } from "./CounterContext";
// import { reducer } from "./reducer";
// import Home from "./Home";

// function App() {

//   const [state, dispatch] = useReducer(reducer, {
//     count: 0,
//   });

//   return (
//     <CounterContext.Provider
//       value={{ state, dispatch }}
//     >
//       <Home />
//     </CounterContext.Provider>
//   );
// }

// export default App;
// ```

// ---

// ## Step 4: Use Context Anywhere

// ```jsx
// import { useContext } from "react";
// import { CounterContext } from "./CounterContext";

// function Home() {

//   const { state, dispatch } = useContext(CounterContext);

//   return (
//     <div>

//       <h2>{state.count}</h2>

//       <button
//         onClick={() => dispatch({ type: "increment" })}
//       >
//         +
//       </button>

//       <button
//         onClick={() => dispatch({ type: "decrement" })}
//       >
//         -
//       </button>

//     </div>
//   );
// }

// export default Home;
// ```

// ---

// # 7. Building Your Own Hook (Custom Hook)

// Custom Hooks allow you to **reuse logic** between components.

// ## Custom Hook

// ```jsx
// // useCounter.js

// import { useState } from "react";

// function useCounter(initialValue = 0) {

//   // Internal state
//   const [count, setCount] = useState(initialValue);

//   // Increase
//   const increment = () => {
//     setCount(count + 1);
//   };

//   // Decrease
//   const decrement = () => {
//     setCount(count - 1);
//   };

//   // Return values
//   return {
//     count,
//     increment,
//     decrement,
//   };
// }

// export default useCounter;
// ```

// ---

// ## Use the Hook

// ```jsx
// import useCounter from "./useCounter";

// function App() {

//   // Reuse counter logic
//   const { count, increment, decrement } = useCounter(5);

//   return (
//     <div>

//       <h2>{count}</h2>

//       <button onClick={increment}>
//         +
//       </button>

//       <button onClick={decrement}>
//         -
//       </button>

//     </div>
//   );
// }

// export default App;
// ```

// ---

// # Quick Revision Table

// | Hook                      | Purpose                               | Basic Syntax                                                  |
// | ------------------------- | ------------------------------------- | ------------------------------------------------------------- |
// | `useState`                | Store component state                 | `const [state, setState] = useState(value)`                   |
// | `useEffect`               | Side effects (API, timer, events)     | `useEffect(() => {}, [])`                                     |
// | `useContext`              | Access shared/global data             | `const value = useContext(MyContext)`                         |
// | `useReducer`              | Manage complex state                  | `const [state, dispatch] = useReducer(reducer, initialState)` |
// | `useRef`                  | Access DOM or persist mutable values  | `const ref = useRef()`                                        |
// | `useReducer + useContext` | Global state management without Redux | `const { state, dispatch } = useContext(Context)`             |
// | Custom Hook               | Reuse stateful logic                  | `function useSomething() { ... }`                             |

// These examples are intentionally minimal and are the most common patterns you'll encounter in React interviews and coursework.
