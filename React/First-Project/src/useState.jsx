// Below are the **basic implementations** of the most commonly used React Hooks with **simple examples** and **comments**.

// ---

// # 1. State Hook (`useState`)

// Used to **store and update data** in a component.

// ```jsx
import { useState } from "react";

function Counter() {
  // count = current state
  // setCount = function to update state
  const [count, setCount] = useState(0);

  return (
    <div>
      <h2>Count: {count}</h2>

      {/* Increase count by 1 */}
      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>

      {/* Decrease count by 1 */}
      <button onClick={() => setCount(count - 1)}>
        Decrement
      </button>
    </div>
  );
}

export default Counter;