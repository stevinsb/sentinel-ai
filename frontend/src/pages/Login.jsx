import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  async function handleLogin() {
    setLoading(true);
    setError("");
    try {
      const res = await axios.post("http://localhost:8000/api/login", {
        email,
        password
      });
      localStorage.setItem("token", res.data.access_token);
      navigate("/dashboard");
    } catch (err) {
      setError("Invalid email or password");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <div style={styles.logo}>⚡ SentinelAI</div>
        <p style={styles.subtitle}>AI-Powered Infrastructure Monitoring</p>

        <input
          style={styles.input}
          type="email"
          placeholder="Email"
          value={email}
          onChange={e => setEmail(e.target.value)}
        />
        <input
          style={styles.input}
          type="password"
          placeholder="Password"
          value={password}
          onChange={e => setPassword(e.target.value)}
          onKeyDown={e => e.key === "Enter" && handleLogin()}
        />

        {error && <p style={styles.error}>{error}</p>}

        <button
          style={loading ? {...styles.button, opacity: 0.7} : styles.button}
          onClick={handleLogin}
          disabled={loading}
        >
          {loading ? "Logging in..." : "Login"}
        </button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    minHeight: "100vh",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    background: "#0f1117"
  },
  card: {
    background: "#1a1d27",
    padding: "40px",
    borderRadius: "12px",
    width: "100%",
    maxWidth: "400px",
    border: "1px solid #2a2d3a"
  },
  logo: {
    fontSize: "28px",
    fontWeight: "700",
    color: "#6366f1",
    marginBottom: "8px",
    textAlign: "center"
  },
  subtitle: {
    color: "#64748b",
    fontSize: "14px",
    textAlign: "center",
    marginBottom: "32px"
  },
  input: {
    width: "100%",
    padding: "12px 16px",
    background: "#0f1117",
    border: "1px solid #2a2d3a",
    borderRadius: "8px",
    color: "#e2e8f0",
    fontSize: "14px",
    marginBottom: "12px",
    outline: "none"
  },
  button: {
    width: "100%",
    padding: "12px",
    background: "#6366f1",
    color: "white",
    border: "none",
    borderRadius: "8px",
    fontSize: "15px",
    fontWeight: "600",
    cursor: "pointer",
    marginTop: "8px"
  },
  error: {
    color: "#ef4444",
    fontSize: "13px",
    marginBottom: "8px"
  }
};