import axios from "axios";
import { useState } from "react";

export default function UploadCard({ setResult, setHistory }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

const handleUpload = async () => {
  if (!file) return alert("Please select an image");

  setLoading(true);   // ⬅️ START loading

  const formData = new FormData();
  formData.append("file", file);

  try {
    const predRes = await axios.post(
      "http://127.0.0.1:8000/predict",
      formData
    );

    const camRes = await axios.post(
      "http://127.0.0.1:8000/gradcam",
      formData,
      { responseType: "blob" }
    );

  setResult({
    prediction: predRes.data.prediction,
    confidence: predRes.data.confidence,
    risk_level: predRes.data.risk_level,
    original: URL.createObjectURL(file),
    gradcam: URL.createObjectURL(camRes.data),
  });

  setHistory(prev => [
  {
    filename: file.name,
    prediction: predRes.data.prediction,
    confidence: (predRes.data.confidence * 100).toFixed(2),
  },
  ...prev.slice(0, 4),
  ]);


  } catch (err) {
    alert("Backend error");
    console.error(err);
  } finally {
    setLoading(false);   // ⬅️ END loading
  }
};

  return (
    <div className="bg-white p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-4">Upload Fundus Image</h2>

      <input type="file" onChange={e => setFile(e.target.files[0])} />

    <button
      onClick={handleUpload}
      disabled={loading}
      className={`mt-4 px-4 py-2 rounded text-white ${
        loading ? "bg-gray-400 cursor-not-allowed" : "bg-blue-600"
      }`}
    >
      {loading ? "Processing..." : "Predict"}
    </button>

    </div>
  );
}


