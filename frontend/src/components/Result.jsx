import React from "react";

function Result({ data }) {
  if (data.error) {
    return (
      <div className="result" style={{ background: "linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%)" }}>
        <h2>Error</h2>
        <p style={{ color: "#d32f2f" }}>{data.error}</p>
      </div>
    );
  }

  return (
    <div className="result">
      <h2>Prediction Result</h2>
      <p><strong>Class:</strong> <span style={{ color: "#667eea", fontSize: "1.2em" }}>{data.class}</span></p>
      <p><strong>Confidence:</strong></p>
      <div style={{ width: "100%", background: "#ddd", borderRadius: "10px", height: "20px", margin: "10px 0" }}>
        <div
          style={{
            width: `${(data.confidence * 100).toFixed(2)}%`,
            background: "linear-gradient(45deg, #667eea, #764ba2)",
            height: "100%",
            borderRadius: "10px",
            transition: "width 0.5s ease"
          }}
        ></div>
      </div>
      <p style={{ textAlign: "center", marginTop: "5px" }}>{(data.confidence * 100).toFixed(2)}%</p>
      <p><strong>Weight:</strong> {data.weight} kg</p>
      <p><strong>CO₂ Saved:</strong> {data.co2_saved} kg</p>
      <p><strong>Recycling Method:</strong> {data.recycling_method}</p>
      <p><strong>Nearest Plant:</strong> {data.nearest_plant}</p>
    </div>
  );
}

export default Result;
