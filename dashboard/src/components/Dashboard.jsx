import { useState } from "react";
import UploadCard from "./UploadCard";
import ResultCard from "./ResultCard";
import HistoryPanel from "./HistoryPanel";
import GanValidation from "./GanValidation";


export default function Dashboard() {
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-3xl font-bold text-center mb-6">
        RP GAN Diagnostic Dashboard
      </h1>

      <a
        href="/metrics"
        className="block text-center mb-6 text-blue-600 underline"
      >
        View Model Evaluation Metrics
      </a>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="flex flex-col gap-6">
          <UploadCard setResult={setResult} setHistory={setHistory} />
          <HistoryPanel history={history} />
        </div>

        <ResultCard result={result} />
      </div>

      <GanValidation />
    </div>
  );
}
