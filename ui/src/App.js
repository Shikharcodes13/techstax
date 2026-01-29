import React from 'react';
import './App.css';
import EventList from './EventList';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>GitHub Webhook Events</h1>
        <p className="subtitle">Real-time activity feed</p>
      </header>
      <main className="App-main">
        <EventList />
      </main>
    </div>
  );
}

export default App;
