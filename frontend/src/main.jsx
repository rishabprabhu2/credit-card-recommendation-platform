import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { CreditCard, BarChart3, Sparkles } from 'lucide-react';
import './style.css';

const API = 'http://localhost:8000';

function App() {
  const [profiles, setProfiles] = useState([]);
  const [selectedProfile, setSelectedProfile] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    fetch(`${API}/profiles?limit=10`).then(res => res.json()).then(data => {
      setProfiles(data);
      setSelectedProfile(data[0]);
    });
    fetch(`${API}/analytics`).then(res => res.json()).then(setAnalytics);
  }, []);

  const getRecommendations = async () => {
    const res = await fetch(`${API}/recommend`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ profile: selectedProfile })
    });
    const data = await res.json();
    setRecommendations(data.recommendations);
  };

  const submitFeedback = async (card, rating, clickedApply) => {
    await fetch(`${API}/feedback`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        user_id: selectedProfile.user_id,
        selected_card: card.card_name,
        recommended_card: recommendations[0].card_name,
        rating,
        clicked_apply: clickedApply,
        feedback_text: rating >= 4 ? 'Helpful recommendation' : 'Could be better'
      })
    });
    const updated = await fetch(`${API}/analytics`).then(res => res.json());
    setAnalytics(updated);
  };

  return (
    <main>
      <section className="hero">
        <div>
          <h1>AI Credit Card Recommendation Platform</h1>
          <p>Analyze spending behavior, travel habits, and financial goals to generate personalized card recommendations.</p>
        </div>
        <Sparkles size={44} />
      </section>

      <section className="grid">
        <div className="panel">
          <h2><CreditCard size={20} /> Spending Profile</h2>
          <select onChange={e => setSelectedProfile(profiles.find(p => p.user_id === Number(e.target.value)))}>
            {profiles.map(profile => <option key={profile.user_id} value={profile.user_id}>User {profile.user_id} - {profile.goal}</option>)}
          </select>
          {selectedProfile && <div className="profile">
            {Object.entries(selectedProfile).map(([key, value]) => <p key={key}><b>{key.replace('_', ' ')}:</b> {value}</p>)}
          </div>}
          <button onClick={getRecommendations}>Generate Recommendations</button>
        </div>

        <div className="panel">
          <h2>Top Recommendations</h2>
          {recommendations.map(card => (
            <div className="card" key={card.card_name}>
              <h3>{card.card_name}</h3>
              <p>{card.issuer}</p>
              <p><b>Score:</b> {card.score}</p>
              <p><b>Estimated Annual Value:</b> ${card.estimated_annual_value}</p>
              <ul>{card.reasons.map(reason => <li key={reason}>{reason}</li>)}</ul>
              <button onClick={() => submitFeedback(card, 5, true)}>This helped</button>
              <button className="secondary" onClick={() => submitFeedback(card, 2, false)}>Not useful</button>
            </div>
          ))}
        </div>
      </section>

      <section className="panel analytics">
        <h2><BarChart3 size={20} /> Product Analytics Dashboard</h2>
        {analytics && <div className="kpi-grid">
          {Object.entries(analytics).map(([key, value]) => (
            <div className="kpi" key={key}>
              <span>{key.replaceAll('_', ' ')}</span>
              <strong>{value}</strong>
            </div>
          ))}
        </div>}
      </section>
    </main>
  );
}

createRoot(document.getElementById('root')).render(<App />);
