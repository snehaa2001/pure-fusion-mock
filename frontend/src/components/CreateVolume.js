import React, { useState } from 'react';
import './CreateVolume.css';

function CreateVolume({ onSubmit, onCancel }) {
  const [formData, setFormData] = useState({
    name: '',
    size_gb: 100,
    performance_class: 'silver',
    protection_policy: 'daily_snapshot',
    environment: 'dev',
    tags: {},
  });
  const [tagInput, setTagInput] = useState({ key: '', value: '' });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({
      ...formData,
      [name]: name === 'size_gb' ? parseInt(value) : value,
    });
    setError('');
  };

  const handleAddTag = () => {
    if (tagInput.key && tagInput.value) {
      setFormData({
        ...formData,
        tags: {
          ...formData.tags,
          [tagInput.key]: tagInput.value,
        },
      });
      setTagInput({ key: '', value: '' });
    }
  };

  const handleRemoveTag = (key) => {
    const newTags = { ...formData.tags };
    delete newTags[key];
    setFormData({
      ...formData,
      tags: newTags,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    if (formData.size_gb < 10 || formData.size_gb > 5000) {
      setError('Volume size must be between 10 and 5000 GB');
      return;
    }

    setLoading(true);
    try {
      await onSubmit(formData);
    } catch (err) {
      setError(err.message);
      setLoading(false);
    }
  };

  return (
    <div className="create-volume-modal">
      <div className="modal-content">
        <h3>Create New Volume</h3>

        {error && <div className="error-message">{error}</div>}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Volume Name *</label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
              placeholder="my-volume"
            />
          </div>

          <div className="form-group">
            <label>Size (GB) *</label>
            <input
              type="number"
              name="size_gb"
              value={formData.size_gb}
              onChange={handleChange}
              min="10"
              max="5000"
              required
            />
            <small>Between 10 and 5000 GB</small>
          </div>

          <div className="form-group">
            <label>Performance Class *</label>
            <select
              name="performance_class"
              value={formData.performance_class}
              onChange={handleChange}
              required
            >
              <option value="gold">Gold - Highest Performance</option>
              <option value="silver">Silver - Balanced Performance</option>
              <option value="bronze">Bronze - Cost Optimized</option>
            </select>
          </div>

          <div className="form-group">
            <label>Protection Policy *</label>
            <select
              name="protection_policy"
              value={formData.protection_policy}
              onChange={handleChange}
              required
            >
              <option value="hourly_snapshot">Hourly Snapshot</option>
              <option value="daily_snapshot">Daily Snapshot</option>
              <option value="none">None</option>
            </select>
          </div>

          <div className="form-group">
            <label>Environment *</label>
            <select
              name="environment"
              value={formData.environment}
              onChange={handleChange}
              required
            >
              <option value="dev">Development</option>
              <option value="test">Testing</option>
              <option value="prod">Production</option>
            </select>
          </div>

          <div className="form-group">
            <label>Tags</label>
            <div className="tags-input">
              <input
                type="text"
                placeholder="Key"
                value={tagInput.key}
                onChange={(e) =>
                  setTagInput({ ...tagInput, key: e.target.value })
                }
              />
              <input
                type="text"
                placeholder="Value"
                value={tagInput.value}
                onChange={(e) =>
                  setTagInput({ ...tagInput, value: e.target.value })
                }
              />
              <button type="button" onClick={handleAddTag} className="btn-add">
                Add
              </button>
            </div>
            {Object.keys(formData.tags).length > 0 && (
              <div className="tags-list">
                {Object.entries(formData.tags).map(([key, value]) => (
                  <div key={key} className="tag-item">
                    <span>
                      {key}: {value}
                    </span>
                    <button
                      type="button"
                      onClick={() => handleRemoveTag(key)}
                      className="btn-remove"
                    >
                      ×
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="form-actions">
            <button
              type="button"
              onClick={onCancel}
              className="btn-secondary"
              disabled={loading}
            >
              Cancel
            </button>
            <button type="submit" className="btn-primary" disabled={loading}>
              {loading ? 'Creating...' : 'Create Volume'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default CreateVolume;
