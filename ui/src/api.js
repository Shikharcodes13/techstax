/**
 * API service for fetching events from backend
 */

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

/**
 * Fetch latest events from backend
 * @param {number} limit - Maximum number of events to fetch
 * @returns {Promise<Array>} Array of event objects
 */
export const fetchEvents = async (limit = 10) => {
  try {
    const response = await fetch(`${API_BASE_URL}/events?limit=${limit}`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error fetching events:', error);
    throw error;
  }
};
