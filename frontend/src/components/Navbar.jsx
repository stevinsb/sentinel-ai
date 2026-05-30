import { useNavigate, useLocation } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();
  const location = useLocation();

  function logout() {
    localStorage.removeItem("token");
    navigate("/login");
  }

  return (
    <nav style={styles.nav}>
      <div style={styles.logo}>⚡ SentinelAI</div>
      <div style={styles.links}>
        <button
          style={location.pathname === "/dashboard" ? styles.activeLink : styles.link}
          onClick={() => navigate("/dashboard")}
        >
          Dashboard
        </button>
        <button
          style={location.pathname === "/incidents" ? styles.activeLink : styles.link}
          onClick={() => navigate("/incidents")}
        >
          Incidents
        </button>
        <button style={styles.logout} onClick={logout}>
          Logout
        </button>
      </div>
    </nav>
  );
}

const styles = {
  nav: {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    padding: "0 32px",
    height: "60px",
    background: "#1a1d27",
    borderBottom: "1px solid #2a2d3a",
    position: "sticky",
    top: 0,
    zIndex: 100
  },
  logo: {
    fontSize: "20px",
    fontWeight: "700",
    color: "#6366f1"
  },
  links: {
    display: "flex",
    gap: "8px",
    alignItems: "center"
  },
  link: {
    padding: "8px 16px",
    background: "none",
    border: "none",
    color: "#64748b",
    fontSize: "14px",
    cursor: "pointer",
    borderRadius: "6px"
  },
  activeLink: {
    padding: "8px 16px",
    background: "#6366f120",
    border: "none",
    color: "#6366f1",
    fontSize: "14px",
    cursor: "pointer",
    borderRadius: "6px",
    fontWeight: "600"
  },
  logout: {
    padding: "8px 16px",
    background: "none",
    border: "1px solid #2a2d3a",
    color: "#64748b",
    fontSize: "14px",
    cursor: "pointer",
    borderRadius: "6px",
    marginLeft: "8px"
  }
};