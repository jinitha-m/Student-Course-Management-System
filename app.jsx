import React, { useState } from "react";

function App() {
  const [count, setCount] = useState(0);

  console.log("Component re-rendered!");

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Virtual DOM Demo</h1>
      <h2>Count: {count}</h2>
      <button onClick={() => setCount(count + 1)}>
        Increase Count
      </button>

      <p>
        Notice: When count changes, only the <b>count</b> part is updated in the
        DOM, not the whole page.
      </p>
    </div>
  );
}

export default App;
