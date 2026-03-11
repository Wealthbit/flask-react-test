# Planner

A simple full-stack app with a React frontend and Flask backend.

## Setup

You'll need Node.js and Python 3 installed.

### Server

```bash
cd server
pip install -r requirements.txt
flask --app app run
```

### Client

```bash
cd client
npm install
npm run dev
```

The frontend dev server proxies API requests to the backend — both need to be running.
