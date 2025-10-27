/**
 * InputForm Component - User input for city and activity
 */

import React, { useState } from 'react';
import './InputForm.css';

const InputForm = ({ onSearch, isLoading }) => {
    const [city, setCity] = useState('');
    const [activity, setActivity] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (city.trim()) {
            onSearch(city.trim(), activity.trim() || null);
        }
    };

    return (
        <form onSubmit={handleSubmit} className="input-form">
            <div className="form-group">
                <label htmlFor="city">City/Location</label>
                <input
                    type="text"
                    id="city"
                    value={city}
                    onChange={(e) => setCity(e.target.value)}
                    placeholder="e.g., Denver, CO or Mount Rainier"
                    required
                    disabled={isLoading}
                    autoFocus
                />
            </div>

            <div className="form-group">
                <label htmlFor="activity">Activity (Optional)</label>
                <input
                    type="text"
                    id="activity"
                    value={activity}
                    onChange={(e) => setActivity(e.target.value)}
                    placeholder="e.g., hiking, cycling, camping"
                    disabled={isLoading}
                />
            </div>

            <button
                type="submit"
                className="submit-btn"
                disabled={isLoading || !city.trim()}
            >
                {isLoading ? 'Checking Weather...' : 'Get Weather'}
            </button>
        </form>
    );
};

export default InputForm;

