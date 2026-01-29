import React, { useState, useEffect, useCallback } from 'react';
import './EventList.css';
import { fetchEvents } from './api';
import { formatEvent } from './utils';

const POLL_INTERVAL = 15000; // 15 seconds

function EventList() {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadEvents = useCallback(async () => {
    try {
      setError(null);
      const data = await fetchEvents(10);
      setEvents(data);
      setLoading(false);
    } catch (err) {
      console.error('Failed to fetch events:', err);
      setError('Unable to fetch events');
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    // Load events immediately
    loadEvents();

    // Set up polling interval
    const intervalId = setInterval(() => {
      loadEvents();
    }, POLL_INTERVAL);

    // Cleanup interval on unmount
    return () => clearInterval(intervalId);
  }, [loadEvents]);

  if (loading && events.length === 0) {
    return (
      <div className="event-list-container">
        <div className="loading">Loading events...</div>
      </div>
    );
  }

  if (error && events.length === 0) {
    return (
      <div className="event-list-container">
        <div className="error">{error}</div>
      </div>
    );
  }

  if (events.length === 0) {
    return (
      <div className="event-list-container">
        <div className="empty-state">No activity yet</div>
      </div>
    );
  }

  return (
    <div className="event-list-container">
      {error && (
        <div className="error-banner">
          {error} (will retry automatically)
        </div>
      )}
      <div className="event-list">
        {events.map((event, index) => (
          <div key={`${event.timestamp}-${index}`} className="event-item">
            <div className="event-content">
              {formatEvent(event)}
            </div>
            <div className="event-meta">
              <span className="event-action-badge">{event.action}</span>
            </div>
          </div>
        ))}
      </div>
      <div className="polling-indicator">
        <span className="polling-dot"></span>
        Polling every 15 seconds
      </div>
    </div>
  );
}

export default EventList;
