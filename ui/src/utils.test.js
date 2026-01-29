import { formatEvent, formatTimestamp } from './utils';

describe('formatTimestamp', () => {
  test('formats UTC timestamp correctly', () => {
    const timestamp = '2021-04-01T21:30:00Z';
    const result = formatTimestamp(timestamp);
    expect(result).toBe('1st April 2021 - 9:30 PM UTC');
  });

  test('formats timestamp with single digit minutes', () => {
    const timestamp = '2021-04-01T09:05:00Z';
    const result = formatTimestamp(timestamp);
    expect(result).toBe('1st April 2021 - 9:05 AM UTC');
  });

  test('formats timestamp with 12:00 PM', () => {
    const timestamp = '2021-04-01T12:00:00Z';
    const result = formatTimestamp(timestamp);
    expect(result).toBe('1st April 2021 - 12:00 PM UTC');
  });

  test('formats timestamp with 12:00 AM', () => {
    const timestamp = '2021-04-01T00:00:00Z';
    const result = formatTimestamp(timestamp);
    expect(result).toBe('1st April 2021 - 12:00 AM UTC');
  });

  test('handles different ordinal suffixes', () => {
    expect(formatTimestamp('2021-04-01T12:00:00Z')).toContain('1st');
    expect(formatTimestamp('2021-04-02T12:00:00Z')).toContain('2nd');
    expect(formatTimestamp('2021-04-03T12:00:00Z')).toContain('3rd');
    expect(formatTimestamp('2021-04-04T12:00:00Z')).toContain('4th');
    expect(formatTimestamp('2021-04-21T12:00:00Z')).toContain('21st');
    expect(formatTimestamp('2021-04-22T12:00:00Z')).toContain('22nd');
    expect(formatTimestamp('2021-04-23T12:00:00Z')).toContain('23rd');
  });
});

describe('formatEvent', () => {
  test('formats PUSH event correctly', () => {
    const event = {
      author: 'Travis',
      action: 'PUSH',
      from_branch: null,
      to_branch: 'staging',
      timestamp: '2021-04-01T21:30:00Z'
    };
    const result = formatEvent(event);
    expect(result).toContain('Travis pushed to staging');
    expect(result).toContain('1st April 2021');
  });

  test('formats PULL_REQUEST event correctly', () => {
    const event = {
      author: 'Travis',
      action: 'PULL_REQUEST',
      from_branch: 'staging',
      to_branch: 'master',
      timestamp: '2021-04-01T09:00:00Z'
    };
    const result = formatEvent(event);
    expect(result).toContain('Travis submitted a pull request from staging to master');
    expect(result).toContain('1st April 2021');
  });

  test('formats MERGE event correctly', () => {
    const event = {
      author: 'Travis',
      action: 'MERGE',
      from_branch: 'dev',
      to_branch: 'master',
      timestamp: '2021-04-02T12:00:00Z'
    };
    const result = formatEvent(event);
    expect(result).toContain('Travis merged branch dev to master');
    expect(result).toContain('2nd April 2021');
  });
});
