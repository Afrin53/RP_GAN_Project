import { useEffect, useState } from "react";
import axios from "axios";
import ModelComparisonChart from "./ModelComparisonChart";

export default function Metrics() {
  const [metrics, setMetrics] = useState(null);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/metrics")
      .then(res => setMetrics(res.data));
  }, []);

  if (!metrics) return <p className="p-6">Loading metrics...</p>;

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-3xl font-bold mb-6 text-center">
        Model Evaluation Metrics
      </h1>

      <div className="grid md:grid-cols-3 gap-6">
        <MetricCard title="Accuracy" value={metrics.accuracy} />
        <MetricCard title="Precision" value={metrics.precision} />
        <MetricCard title="Recall" value={metrics.recall} />
        <MetricCard title="F1 Score" value={metrics.f1_score} />
        <MetricCard title="ROC-AUC" value={metrics.roc_auc} />
      </div>

      <div className="bg-white p-6 rounded-xl shadow mt-8">
        <h2 className="text-xl font-semibold mb-4">
          Confusion Matrix
        </h2>
        <img
          src="http://127.0.0.1:8000/metrics/confusion_matrix.png"
          className="mx-auto rounded"
        />
      </div>
      <ModelComparisonChart />
    </div>
  );
}

function MetricCard({ title, value }) {
  return (
    <div className="bg-white p-6 rounded-xl shadow text-center">
      <p className="text-gray-600">{title}</p>
      <p className="text-2xl font-bold">
        {(value * 100).toFixed(2)}%
      </p>
    </div>
  );
}
