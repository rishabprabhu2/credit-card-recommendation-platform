# AI Credit Card Recommendation Platform

A full-stack recommendation platform that analyzes simulated spending profiles and recommends credit cards based on spending categories, travel habits, financial goals, and user feedback.

## Features

- Generates 500+ simulated user spending profiles
- Recommends credit cards using a weighted scoring model
- Explains why each card was recommended
- Tracks user feedback and recommendation accuracy
- Provides analytics dashboards for 10+ product KPIs
- Includes FastAPI backend and React frontend

## Tech Stack

- Backend: Python, FastAPI, Pandas, NumPy
- Frontend: React, Vite, JavaScript
- API: REST endpoints
- Data: Simulated CSV data

## How to Run

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at: http://localhost:8000

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

## API Endpoints

- `GET /cards` - View available credit cards
- `GET /profiles` - View simulated user profiles
- `POST /recommend` - Generate recommendations for a user profile
- `POST /feedback` - Submit user feedback
- `GET /analytics` - View product KPI dashboard metrics

## Resume Description

Built an AI-powered credit card recommendation platform using Python, React, and REST APIs that analyzed 500+ simulated spending profiles to generate personalized card recommendations based on spending behavior, travel habits, and financial goals. Added feedback tracking and analytics dashboards monitoring 10+ KPIs, including recommendation accuracy, feature adoption, user engagement, average reward value, and conversion intent.
