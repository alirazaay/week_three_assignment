// Step 1

// Create Context

import { createContext } from "react";

const UserContext = createContext();
// Step 2

// Provide Value

<UserContext.Provider value="Ali">
  <App />
</UserContext.Provider>;
// Step 3

// Consume Value

import { useContext } from "react";

function Child() {
  const user = useContext(UserContext);

  return <h1>{user}</h1>;
}

// Output

// Ali
