// Reducers should always return a new state object.
function reducer(state, action) {
  switch (action.type) {
    case "increment":
      return {
        count: state.count + 1,
      };

    default:
      return state;
  }
}
const [state, dispatch] = useReducer(
  reducer,

  { count: 0 },
);

<button
  onClick={() =>
    dispatch({
      type: "increment",
    })
  }
>
  +
</button>;

// useReducer with Context
const CountContext = createContext();
<CountContext.Provider
  value={{
    state,

    dispatch,
  }}
>
  <App />
</CountContext.Provider>;
const {
  state,

  dispatch,
} = useContext(CountContext);

<button
  onClick={() =>
    dispatch({
      type: "increment",
    })
  }
>
  +
</button>;
