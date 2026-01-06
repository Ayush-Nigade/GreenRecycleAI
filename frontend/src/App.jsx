import React, { useState } from "react";
import UploadForm from "./components/UploadForm";
import Result from "./components/Result";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="app">
      <h1>E-Waste Classifier</h1>
      <UploadForm setResult={setResult} />
      {result && <Result data={result} />}
    </div>
  );
}

export default App;
 