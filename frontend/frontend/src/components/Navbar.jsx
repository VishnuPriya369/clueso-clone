// import { Link } from "react-router-dom";

// function Navbar() {
//   const token = localStorage.getItem("access_token");

//   return (
//     <nav>
//       <Link to="/">Login</Link>
//       <Link to="/signup">Signup</Link>
//       {token && <Link to="/dashboard">Dashboard</Link>}
//     </nav>
//   );
// }

// export default Navbar;


import { useNavigate } from "react-router-dom";

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("access");
    localStorage.removeItem("refresh");
    navigate("/login");
  };

  return (
    <nav>
      <button onClick={handleLogout}>Logout</button>
    </nav>
  );
};

export default Navbar;
