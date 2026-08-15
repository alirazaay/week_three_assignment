// # 2. Effect Hook (`useEffect`)

// Used for **side effects** like API calls, timers, event listeners, etc.

// ```jsx
import { useState, useEffect } from "react";

function Example() {
  const [count, setCount] = useState(0);

  // Runs every time count changes
  useEffect(() => {
    console.log("Count changed:", count);
  }, [count]); // Dependency array

  return (
    <div>
      <h2>{count}</h2>

      <button onClick={() => setCount(count + 1)}>Increase</button>
    </div>
  );
}

export default Example;
// ```

// ### Run Once (Component Mount)

// ```jsx
useEffect(() => {
  console.log("Component Mounted");
}, []);
// ```

// ### Cleanup Example

// ```jsx
useEffect(() => {
  console.log("Started");

  return () => {
    console.log("Component Unmounted");
  };
}, []);
// ```
