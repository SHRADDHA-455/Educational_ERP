// src/pages/Dashboard.jsx
// Dashboard page showing key statistics
import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL;

const Dashboard = () => {
  const [stats, setStats] = useState({
    employee_count: 0,
    student_count: 0,
    course_count: 0,
    inventory_count: 0,
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const token = localStorage.getItem('access_token');
        const response = await axios.get(`${API_URL}/core/dashboard_stats/`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        });
        setStats(response.data);
      } catch (err) {
        setError("Failed to fetch dashboard data.");
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>{error}</div>;

  return (
    <div className="card">
      <h1>Dashboard</h1>
      <div className="grid-container">
        <div className="dashboard-card card">
          <h2>{stats.employee_count}</h2>
          <p>Employees</p>
        </div>
        <div className="dashboard-card card">
          <h2>{stats.student_count}</h2>
          <p>Students</p>
        </div>
        <div className="dashboard-card card">
          <h2>{stats.course_count}</h2>
          <p>Courses</p>
        </div>
        <div className="dashboard-card card">
          <h2>{stats.inventory_count}</h2>
          <p>Inventory Items</p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;