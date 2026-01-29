/**
 * Utility functions for formatting events and timestamps
 */

/**
 * Format timestamp from UTC string to readable format
 * @param {string} timestamp - UTC timestamp string (e.g., "2021-04-01T21:30:00Z")
 * @returns {string} Formatted timestamp (e.g., "1st April 2021 - 9:30 PM UTC")
 */
export const formatTimestamp = (timestamp) => {
  try {
    const date = new Date(timestamp);
    
    // Get day with ordinal suffix
    const day = date.getUTCDate();
    const dayWithOrdinal = getOrdinalSuffix(day);
    
    // Get month name
    const monthNames = [
      'January', 'February', 'March', 'April', 'May', 'June',
      'July', 'August', 'September', 'October', 'November', 'December'
    ];
    const month = monthNames[date.getUTCMonth()];
    
    // Get year
    const year = date.getUTCFullYear();
    
    // Get 12-hour time
    let hours = date.getUTCHours();
    const minutes = date.getUTCMinutes();
    const ampm = hours >= 12 ? 'PM' : 'AM';
    hours = hours % 12;
    hours = hours ? hours : 12; // 0 should be 12
    const minutesStr = minutes < 10 ? `0${minutes}` : minutes;
    
    return `${dayWithOrdinal} ${month} ${year} - ${hours}:${minutesStr} ${ampm} UTC`;
  } catch (error) {
    console.error('Error formatting timestamp:', error);
    return timestamp; // Return original if formatting fails
  }
};

/**
 * Get ordinal suffix for a number (1st, 2nd, 3rd, 4th, etc.)
 * @param {number} n - Number
 * @returns {string} Number with ordinal suffix
 */
const getOrdinalSuffix = (n) => {
  const j = n % 10;
  const k = n % 100;
  
  if (j === 1 && k !== 11) {
    return n + 'st';
  }
  if (j === 2 && k !== 12) {
    return n + 'nd';
  }
  if (j === 3 && k !== 13) {
    return n + 'rd';
  }
  return n + 'th';
};

/**
 * Format event to display message
 * @param {Object} event - Event object
 * @returns {string} Formatted message
 */
export const formatEvent = (event) => {
  const { author, action, from_branch, to_branch, timestamp } = event;
  const formattedTimestamp = formatTimestamp(timestamp);
  
  switch (action) {
    case 'PUSH':
      return `${author} pushed to ${to_branch} on ${formattedTimestamp}`;
    
    case 'PULL_REQUEST':
      return `${author} submitted a pull request from ${from_branch} to ${to_branch} on ${formattedTimestamp}`;
    
    case 'MERGE':
      return `${author} merged branch ${from_branch} to ${to_branch} on ${formattedTimestamp}`;
    
    default:
      return `${author} performed ${action} on ${formattedTimestamp}`;
  }
};
