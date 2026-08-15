// # 3. Context Hook (`useContext`)

// Used to **share data globally** without prop drilling.

// ## Step 1: Create Context

// ```jsx
// // UserContext.js

import { createContext } from "react";

// Create Context
export const UserContext = createContext();
// ```

// ---

// ## Step 2: Provide Context

// ```jsx
import { UserContext } from "./UserContext";
import Child from "./Child";

function App() {
  const username = "Ali";

  return (
    <UserContext.Provider value={username}>
      <Child />
    </UserContext.Provider>
  );
}

export default App;
// ```

// ---

// ## Step 3: Consume Context

// ```jsx
import { useContext } from "react";
import { UserContext } from "./UserContext";

function Child() {
  // Receive data from Context
  const user = useContext(UserContext);

  return <h2>Welcome {user}</h2>;
}

export default Child;