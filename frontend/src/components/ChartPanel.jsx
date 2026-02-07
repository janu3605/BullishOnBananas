import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Tooltip
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip);

export default function ChartPanel({ prediction }) {
  const labels = ["-6", "-5", "-4", "-3", "-2", "-1", "Now"];
  const values = labels.map((_, index) => 40 + index * 8 + prediction.score * 10);

  const data = {
    labels,
    datasets: [
      {
        label: "Prediction",
        data: values,
        borderColor: "#ffd166",
        backgroundColor: "rgba(255, 209, 102, 0.2)",
        tension: 0.4
      }
    ]
  };

  const options = {
    plugins: {
      legend: { display: false }
    },
    scales: {
      x: { ticks: { color: "#8aa4c0" }, grid: { color: "#223043" } },
      y: { ticks: { color: "#8aa4c0" }, grid: { color: "#223043" } }
    }
  };

  return (
    <div className="panel-card">
      <h3>Prediction Graph</h3>
      <div className="chart">
        <Line data={data} options={options} />
        <div className="chart-note">
          {prediction.note || "Market dipped because cats were sleepy."}
        </div>
      </div>
    </div>
  );
}
