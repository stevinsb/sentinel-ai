import { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";

export default function Incidents() {
  const [incidents, setIncidents] = useState([]);

  async function fetchIncidents() {
    try {
      const token = localStorage.getItem("token");
      const res = await axios.get("http://localhost:8000/api/incidents/", {
        headers: { Authorization: `Bearer ${token}` }
      });
      setIncidents(res.data);
    } catch (err) {
      console.error(err);
    }
  }

  useEffect(() => {
    fetchIncidents();
    const interval = setInterval(fetchIncidents, 10000);
    return () => clearInterval(interval);
  }, []);

  function severityColor(s) {
    if (s === "critical") return "#ef4444";
    if (s === "warning") return "#f59e0b";
    return "#22d3ee";
  }

  function statusColor(s) {
    return s === "open" ? "#f59e0b" : "#22d3ee";
  }

  return (
    <div>
      <Navbar />
      <div style={styles.container}>
        <div style={styles.header}>
          <h1 style={styles.heading}>Incidents</h1>
          <span style={styles.badge}>{incidents.length} total</span>
        </div>

        {incidents.length === 0 ? (
          <div style={styles.empty}>No incidents detected yet</div>
        ) : (
          <div>
            {incidents.map(inc => (
              <div key={inc.id} style={styles.incidentCard}>
                <div style={styles.cardHeader}>
                  <span style={styles.titleCell}>{inc.title}</span>
                  <div style={styles.pills}>
                    <span style={{
                      ...styles.pill,
                      background: severityColor(inc.severity) + "20",
                      color: severityColor(inc.severity)
                    }}>
                      {inc.severity}
                    </span>
                    <span style={{
                      ...styles.pill,
                      background: statusColor(inc.status) + "20",
                      color: statusColor(inc.status)
                    }}>
                      {inc.status}
                    </span>
                    <span style={styles.time}>
                      {new Date(inc.created_at).toLocaleString()}
                    </span>
                  </div>
                </div>

                {inc.ai_root_cause && (
                  <div style={styles.aiBox}>
                    <p style={styles.aiLabel}>🤖 AI Analysis</p>
                    <p style={styles.aiText}>{inc.ai_root_cause}</p>
                  </div>
                )}

                {inc.ai_solutions && (
                  <div style={styles.solutionsBox}>
                    <p style={styles.aiLabel}>💡 Suggested Fixes</p>
                    {JSON.parse(inc.ai_solutions).map((s, i) => (
                      <p key={i} style={styles.solution}>
                        {s.rank}. {s.action}
                      </p>
                    ))}
                  </div>
                )}

                {!inc.ai_root_cause && (
                  <p style={styles.analyzing}>⏳ AI is analyzing this incident...</p>
                )}
              </div>
            ))}
          </div>
        )}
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
  header: {
    display: "flex",
    alignItems: "center",
    gap: "12px",
    marginBottom: "24px"
  },
  heading: {
    fontSize: "24px",
    fontWeight: "700",
    color: "#e2e8f0"
  },
  badge: {
    background: "#6366f120",
    color: "#6366f1",
    padding: "4px 10px",
    borderRadius: "99px",
    fontSize: "13px"
  },
  empty: {
    background: "#1a1d27",
    border: "1px solid #2a2d3a",
    borderRadius: "12px",
    padding: "48px",
    textAlign: "center",
    color: "#64748b"
  },
  incidentCard: {
    background: "#1a1d27",
    border: "1px solid #2a2d3a",
    borderRadius: "10px",
    padding: "16px 20px",
    marginBottom: "12px"
  },
  cardHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "flex-start",
    marginBottom: "12px",
    flexWrap: "wrap",
    gap: "8px"
  },
  titleCell: {
    fontSize: "14px",
    color: "#e2e8f0",
    fontWeight: "500"
  },
  pills: {
    display: "flex",
    gap: "8px",
    alignItems: "center",
    flexWrap: "wrap"
  },
  pill: {
    display: "inline-block",
    padding: "3px 10px",
    borderRadius: "99px",
    fontSize: "12px",
    fontWeight: "500"
  },
  time: {
    fontSize: "12px",
    color: "#64748b"
  },
  aiBox: {
    background: "#6366f110",
    border: "1px solid #6366f130",
    borderRadius: "8px",
    padding: "12px",
    marginBottom: "10px"
  },
  solutionsBox: {
    background: "#22d3ee10",
    border: "1px solid #22d3ee30",
    borderRadius: "8px",
    padding: "12px"
  },
  aiLabel: {
    fontSize: "12px",
    fontWeight: "600",
    color: "#64748b",
    marginBottom: "6px"
  },
  aiText: {
    fontSize: "13px",
    color: "#e2e8f0",
    lineHeight: "1.6"
  },
  solution: {
    fontSize: "13px",
    color: "#e2e8f0",
    lineHeight: "1.8"
  },
  analyzing: {
    fontSize: "12px",
    color: "#64748b",
    fontStyle: "italic"
  }
};