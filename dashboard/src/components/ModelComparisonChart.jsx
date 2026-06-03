import React from "react";
import comparison from "../data/modelComparison.json";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  ResponsiveContainer
} from "recharts";

const ModelComparisonChart = () => {
  const data = [
  {
    metric: "Accuracy",
    Baseline: 0.940,
    GAN: 0.956
  },
  {
    metric: "Precision",
    Baseline: 0.920,
    GAN: 0.942
  },
  {
    metric: "Recall",
    Baseline: 0.948,
    GAN: 0.961
  },
  {
    metric: "F1 Score",
    Baseline: 0.932,
    GAN: 0.951
  }
];

  return (
    <div style={{ width: "100%", height: 350 }}>
      <h3 className="text-center mt-5">Baseline vs GAN-Augmented Model Performance</h3>
      <ResponsiveContainer>
        <BarChart data={data}>
          <XAxis dataKey="metric" />
          <YAxis domain={[0.9, 1]} />
          <Tooltip />
          <Legend />
          <Bar dataKey="Baseline" fill="#8884d8"/>
          <Bar dataKey="GAN" fill="#82ca9d" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default ModelComparisonChart;
