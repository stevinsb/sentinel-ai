import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from "recharts";
import axios from "axios";

export default function MetricsChart() {
  const [data, setData] = useState([]);

  async function fetchMetrics() {
    try {
      const token = localStorage.getItem("token");
      const res = await axios.get("http://localhost:8000/api/metrics/latest", {
        headers: { Authorization: `Bearer ${token}` }
      });
      const formatted = res.data.reverse().map(m => ({
        time: new Date(m.timestamp).toLocaleTimeString(),
        CPU: parseFloat(m.cpu.toFixed(1)),
        RAM: parseFloat(m.ram.toFixed(1)),
        Disk: parseFloat(m.disk.toFixed(1))
      }));
      setData(formatted);
    } catch (err) {
      console.error("Failed to fetch metrics", err);
    }
  }

  useEffect(() => {
    fetchMetrics();
    const interval = setInterval(fetchMetrics, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={styles.card}>
      <h3 style={styles.title}>Live System Metrics</h3>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data}>
          <XAxis dataKey="time" tick={{ fill: "#64748b", fontSize: 11 }} />
          <YAxis domain={[0, 100]} tick={{ fill: "#64748b", fontSize: 11 }} />
          <Tooltip
            contentStyle={{ background: "#1a1d27", border: "1px solid #2a2d3a", borderRadius: "8px" }}
            labelStyle={{ color: "#e2e8f0" }}
          />
          <Legend />
          <Line type="monotone" dataKey="CPU" stroke="#6366f1" dot={false} strokeWidth={2} />
          <Line type="monotone" dataKey="RAM" stroke="#22d3ee" dot={false} strokeWidth={2} />
          <Line type="monotone" dataKey="Disk" stroke="#f59e0b" dot={false} strokeWidth={2} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

const styles = {
  card: {
    background: "#1a1d27",
    border: "1px solid #2a2d3a",
    borderRadius: "12px",
    padding: "24px",
    marginBottom: "24px"
  },
  title: {
    fontSize: "16px",
    fontWeight: "600",
    color: "#e2e8f0",
    marginBottom: "20px"
  }
};