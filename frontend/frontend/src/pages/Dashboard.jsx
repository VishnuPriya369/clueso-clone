// import { useEffect } from "react";
// import axios from "axios";
// import { useNavigate } from "react-router-dom";
// import Navbar from "../components/Navbar";

// function Dashboard() {
//   const navigate = useNavigate();

//   useEffect(() => {
//     const token = localStorage.getItem("access");

//     if (!token) {
//       navigate("/login");
//       return;
//     }

//     axios
//       .get("http://127.0.0.1:8000/api/secure/", {
//         headers: {
//           Authorization: `Bearer ${token}`,
//         },
//       })
//       .then((res) => {
//         console.log("Secure data:", res.data);
//       })
//       .catch((err) => {
//         console.error("Unauthorized", err);
//         localStorage.removeItem("access");
//         localStorage.removeItem("refresh");
//         navigate("/login");
//       });
//   }, [navigate]);

//   return (
//     <>
//       <Navbar />
//       <h1>Dashboard</h1>
//       <p>You are logged in 🎉</p>
//     </>
//   );
// }

// export default Dashboard;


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
