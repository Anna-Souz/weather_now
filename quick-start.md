# 🚀 Quick Start Guide

Get Smart Weather Now up and running in minutes!

## Backend Setup

1. Navigate to backend directory:
```bash
cd smart-weather-now
```

2. Create and activate virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
uvicorn app:app --reload
```

✅ Backend running at: `http://localhost:8000`
📚 API Docs: `http://localhost:8000/docs`

## Frontend Setup

1. Open a new terminal and navigate to frontend directory:
```bash
cd smart-weather-now-frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

✅ Frontend running at: `http://localhost:3000`

## Test It Out!

1. Open your browser: `http://localhost:3000`
2. Enter a city (e.g., "Denver, CO")
3. Optionally add an activity (e.g., "hiking")
4. Click "Get Weather"
5. Enjoy your personalized weather report! 🌤️

## Example Cities to Try

- Denver, CO
- Seattle, WA
- Mount Rainier
- New York, NY
- San Francisco, CA

## Example Activities

- hiking
- cycling
- camping
- running
- climbing

Have fun! 🎉

