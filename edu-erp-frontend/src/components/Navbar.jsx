// src/components/Navbar.jsx
// Navigation bar component
import React from 'react';
import { Link, useNavigate } from 'react-router-dom';

const Navbar = () => {
  const navigate = useNavigate();
  const token = localStorage.getItem('access_token');

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <Link to="/" style={{ textDecoration: 'none', color: 'white' }}>
        <h1>Edu ERP</h1>
      </Link>
      <div className="navbar-links">
        {token ? (
          <>
            <Link to="/">Dashboard</Link>
            <Link to="/employees">Employees</Link>
            <a href="#" onClick={handleLogout}>Logout</a>
          </>
        ) : (
          <Link to="/login">Login</Link>
        )}
      </div>
    </nav>
  );
};

export default Navbar;