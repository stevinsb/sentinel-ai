import { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";
import MetricsChart from "../components/MetricsChart";

export default function Dashboard() {
  const [latest, setLatest] = useState(null);

  async function fetchLatest() {
    try {
      const token = localStorage.getItem("token");
      const res = await axios.get("http://localhost:8000/api/metrics/latest", {
        headers: { Authorization: `Bearer ${token}` }
      });
      if (res.data.length > 0) setLatest(res.data[0]);
    } catch (err) {
      console.error(err);
    }
  }

  useEffect(() => {
    fetchLatest();
    const interval = setInterval(fetchLatest, 5000);
    return () => clearInterval(interval);
  }, []);

  function getColor(value) {
    if (value > 85) return "#ef4444";
    if (value > 60) return "#f59e0b";
    return "#22d3ee";
  }

  return (
    <div>
      <Navbar />
      <div style={styles.container}>
        <h1 style={styles.heading}>System Overview</h1>

        {latest && (
          <div style={styles.cards}>
            {[
              { label: "CPU Usage", value: latest.cpu },
              { label: "RAM Usage", value: latest.ram },
              { label: "Disk Usage", value: latest.disk }
            ].map(item => (
              <div key={item.label} style={styles.statCard}>
                <p style={styles.statLabel}>{item.label}</p>
                <p style={{...styles.statValue, color: getColor(item.value)}}>
                  {item.value.toFixed(1)}%
                </p>
              </div>
            ))}
          </div>
        )}

        <MetricsChart />

        <div style={styles.statusCard}>
          <span style={styles.dot}></span>
          SentinelAI monitoring is active
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "1100px",
    margin: "0 auto",
    padding: "32px 24px"
  },
  heading: {
    fontSize: "24px",
    fontWeight: "700",
    color: "#e2e8f0",
    marginBottom: "24px"
  },
  cards: {
    display: "grid",
    gridTemplateColumns: "repeat(3, 1fr)",
    gap: "16px",
    marginBottom: "24px"
  },
  statCard: {
    background: "#1a1d27",
    border: "1px solid #2a2d3a",
    borderRadius: "12px",
    padding: "24px"
  },
  statLabel: {
    fontSize: "13px",
    color: "#64748b",
    marginBottom: "8px"
  },
  statValue: {
    fontSize: "36px",
    fontWeight: "700"
  },
  statusCard: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    background: "#1a1d27",
    border: "1px solid #2a2d3a",
    borderRadius: "12px",
    padding: "16px 24px",
    fontSize: "14px",
    color: "#64748b"
  },
  dot: {
    width: "8px",
    height: "8px",
    borderRadius: "50%",
    background: "#22d3ee",
    display: "inline-block"
  }
};