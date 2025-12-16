

import { useEffect } from "react";
import axios from "axios";

function Dashboard() {
  useEffect(() => {
    axios.get("http://127.0.0.1:8000/api/secure/", {
      headers: {
        Authorization: `Bearer ${localStorage.getItem("access")}`,
      },
    });
  }, []);

  return <h1>Dashboard</h1>;
}

export default Dashboard;
