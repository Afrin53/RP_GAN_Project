import { useState } from "react";

export default function ResultCard({ result }) {
  const [showCam, setShowCam] = useState(true);
  const riskColor = {
  "High Risk": "text-red-600",
  "Moderate Risk": "text-yellow-600",
  "Low Risk": "text-green-600",
};

  if (!result) {
    return (
      <div className="bg-white p-6 rounded-xl shadow">
        <p>No prediction yet</p>
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-4 text-center">Prediction Result</h2>

      <p><b>Diagnosis:</b> {result.prediction}</p>

      <p>
        <b>Confidence:</b> {(result.confidence * 100).toFixed(2)}%
      </p>

      <p className={riskColor[result.risk_level]}>
        <b>Risk Level:</b> {result.risk_level}
      </p>

      <button
        onClick={() => setShowCam(!showCam)}
        className="mt-3 bg-gray-700 text-white px-3 py-1 rounded"
      >
        {showCam ? "Hide Grad-CAM" : "Show Grad-CAM"}
      </button>

      <div className="grid grid-cols-2 gap-4 mt-4">
        <div>
          <p className="text-sm font-semibold mb-1">Original</p>
          <img src={result.original} className="rounded" />
        </div>

        {showCam && (
          <div>
            <p className="text-sm font-semibold mb-1">Grad-CAM</p>
            <img src={result.gradcam} className="rounded" />
          </div>
        )}

      </div>
       {showCam && (
          <p className="mt-4 text-sm text-black-600 italic">
          Highlighted regions indicate areas contributing most to the model’s decision,
          corresponding to photoreceptor degeneration patterns typically observed in
          Retinitis Pigmentosa.
          </p>
       )}
    </div>
  );
}


