import React, { useState, useEffect, useCallback } from 'react';
import { api } from '../services/api';
import CreateVolume from './CreateVolume';
import './Dashboard.css';

function Dashboard({ onLogout }) {
  const [volumes, setVolumes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [deleteConfirm, setDeleteConfirm] = useState(null);

  const fetchVolumes = useCallback(async (showLoader = true) => {
    try {
      if (showLoader) setLoading(true);
      const data = await api.getVolumes();
      setVolumes(data);
      setError('');
    } catch (err) {
      setError(err.message);
      if (err.message.includes('Session expired')) {
        onLogout();
      }
    } finally {
      if (showLoader) setLoading(false);
    }
  }, [onLogout]);

  useEffect(() => {
    fetchVolumes();
  }, [fetchVolumes]);

  useEffect(() => {
    const hasCreatingVolumes = volumes.some(v => v.status === 'creating');

    if (hasCreatingVolumes) {
      const interval = setInterval(() => {
        fetchVolumes(false);
      }, 3000);

      return () => clearInterval(interval);
    }
  }, [volumes, fetchVolumes]);

  const handleCreateVolume = async (volumeData) => {
    try {
      await api.createVolume(volumeData);
      setShowCreateForm(false);
      await fetchVolumes();
    } catch (err) {
      throw err;
    }
  };

  const handleDeleteVolume = async (volumeId) => {
    try {
      await api.deleteVolume(volumeId);
      setDeleteConfirm(null);
      await fetchVolumes();
    } catch (err) {
      setError(err.message);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString();
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>Pure Fusion Storage Portal</h1>
        <button onClick={onLogout} className="btn-logout">
          Logout
        </button>
      </header>

      <div className="dashboard-content">
        {error && <div className="error-message">{error}</div>}

        <div className="actions-bar">
          <h2>My Volumes</h2>
          <button
            onClick={() => setShowCreateForm(true)}
            className="btn-primary"
          >
            Create Volume
          </button>
        </div>

        {showCreateForm && (
          <CreateVolume
            onSubmit={handleCreateVolume}
            onCancel={() => setShowCreateForm(false)}
          />
        )}

        {loading ? (
          <div className="loading">Loading volumes...</div>
        ) : volumes.length === 0 ? (
          <div className="empty-state">
            <p>No volumes found. Create your first volume to get started.</p>
          </div>
        ) : (
          <div className="table-container">
            <table className="volumes-table">
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Size (GB)</th>
                  <th>Performance Class</th>
                  <th>Protection Policy</th>
                  <th>Environment</th>
                  <th>Status</th>
                  <th>Created At</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {volumes.map((volume) => (
                  <tr key={volume.id}>
                    <td>{volume.name}</td>
                    <td>{volume.size_gb}</td>
                    <td>
                      <span className={`badge badge-${volume.performance_class}`}>
                        {volume.performance_class}
                      </span>
                    </td>
                    <td>{volume.protection_policy.replace('_', ' ')}</td>
                    <td>
                      <span className={`badge badge-${volume.environment}`}>
                        {volume.environment}
                      </span>
                    </td>
                    <td>
                      <span className={`status status-${volume.status}`}>
                        {volume.status}
                      </span>
                    </td>
                    <td>{formatDate(volume.created_at)}</td>
                    <td>
                      {deleteConfirm === volume.id ? (
                        <div className="confirm-delete">
                          <button
                            onClick={() => handleDeleteVolume(volume.id)}
                            className="btn-confirm"
                          >
                            Confirm
                          </button>
                          <button
                            onClick={() => setDeleteConfirm(null)}
                            className="btn-cancel"
                          >
                            Cancel
                          </button>
                        </div>
                      ) : (
                        <button
                          onClick={() => setDeleteConfirm(volume.id)}
                          className="btn-delete"
                        >
                          Delete
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
