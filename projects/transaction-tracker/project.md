# Transaction Tracker

## The Scenario

You're a developer on a small product team. Your PM has just dropped this in your Slack:

> "Hey — finance team exported 6 months of transaction data from the old system. Can you build out the transaction tracker feature we've been talking about? Here's the CSV. The starter app is already set up with Flask and React. Let me know when it's ready for review."

This is your task. Treat it like real work — something you'd push to production and present in a code review. We're not looking for a hackathon prototype; we want to see how you build software when it matters.

---

## What You're Given

### Starter Application
A minimal Flask + React application:

- **Backend**: Flask with SQLite, running on `http://localhost:5000`
- **Frontend**: React 19 + Vite, running on `http://localhost:5173`
- **Connection**: Vite dev proxy routes `/api/*` to the Flask backend
- **Existing code**: A simple CRUD "items" feature (for reference, not to keep)

To run:
```bash
# Terminal 1 — Backend
cd server
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
flask --app app run

# Terminal 2 — Frontend
cd client
npm install
npm run dev
```

### Data File
`transactions.csv` — ~200 transactions exported from a legacy system. Each row contains a transaction ID, date, description, and amount.

> **Note**: This data came from a legacy export. It may not be perfectly clean. Handle it accordingly.

---

## What You Need To Build

A transaction tracker feature that lets users upload, view, analyze, and categorize their transaction data.

### Core Requirements (all tiers)

1. **CSV Processing** — Upload and parse the CSV file. Store the data in the database via the Flask backend. Handle whatever issues you find in the data.

2. **Transaction List** — Display all transactions in a table or list. Support sorting and basic filtering.

3. **Category System** — Design and implement a categorization system. The CSV has no categories — that's intentional. How you approach this (manual tagging, rules-based, auto-detection, or something else) is up to you.

4. **Visualizations** — Charts that help a user understand their spending. At minimum: spending over time, and spending by category.

5. **Presentation** — The frontend should look like a product, not a prototype. You're free to use any UI library or CSS approach. We're not judging your design skills — we're checking that you care about the user experience.

---

## Scope Tiers

Your interviewer will tell you which tier applies. Each tier builds on the previous.

---

### Tier 1 — Sprint (2-3 hours)

Deliver a working feature with clean code. We know the time is tight — prioritize working software and good architecture over quantity of features.

**Requirements:**
- CSV upload, parsing, and storage via API
- Transaction table with sorting by date, amount, description
- Manual category assignment (create categories, assign to transactions)
- Two visualizations (spending over time + spending by category)
- Clean, organized code structure (show us how you'd architect something larger)
- Data quality issues in the CSV should be handled, not ignored

**What we're evaluating:**
- Can you ship a working feature under pressure?
- Is the code organized the way you'd want to maintain it long-term?
- Did you actually test with the data, or just assume it's clean?

---

### Tier 2 — Standard (4-6 hours)

A solid, complete feature that's ready for a real code review.

**Everything in Tier 1, plus:**
- Search and text filtering across transactions
- Category management (create, edit, delete, merge categories)
- Bulk categorization (select multiple transactions, assign category)
- Dashboard with summary statistics (total spending, average transaction, top categories, monthly trends)
- At least 3 distinct visualization types
- Data validation — surface the issues you found in the CSV to the user (a data quality report, warnings on import, etc.)
- Responsive layout that works on tablet-width screens
- Unit tests for your core backend logic (API routes, data processing)

**What we're evaluating:**
- Feature completeness and attention to detail
- How you handle messy real-world data
- Testing discipline — do you test the important paths?
- UX: is this something a real user could navigate?

---

### Tier 3 — Thorough (1 day)

Production-grade work. We want to see the full depth of your engineering ability.

**Everything in Tier 2, plus:**
- Auto-categorization: a rules engine or pattern-matching system that suggests/assigns categories automatically based on transaction descriptions
- Pagination or virtual scrolling for the transaction list
- Advanced visualizations (month-over-month trends, category breakdowns over time, spending anomaly highlighting)
- Recurring transaction detection (identify subscriptions/regular payments)
- Frontend and backend test coverage for all critical paths
- Proper error states, loading states, and empty states throughout the UI
- Export functionality (filtered data back to CSV or similar)

**What we're evaluating:**
- Architectural decisions at scale — does the code hold up as features grow?
- How sophisticated is your categorization logic?
- Edge case handling and defensive programming
- Polish: loading spinners, error messages, empty states, confirmations

---

### Tier 4 — Showcase (no time limit)

This is your portfolio piece. Go deep on whatever interests you.

**Everything in Tier 3, plus (pick what excites you):**
- Smart categorization that learns from user corrections
- Budget thresholds with visual indicators (over/under budget by category)
- Date range selection with comparison periods ("this month vs last month")
- Split transaction support (one transaction across multiple categories)
- Drag-and-drop category assignment
- Full E2E test suite
- API documentation
- Accessibility audit (keyboard navigation, screen reader support)
- Performance optimization with evidence (show your work — before/after metrics, explain what you optimized and why)

**What we're evaluating:**
- Depth of engineering thinking
- What did you choose to invest time in, and why?
- Code quality at scale — is it still readable and maintainable?

---

## General Guidance

- **Use whatever tools you want.** AI assistants, libraries, frameworks, component libraries — all fair game. But you own every line. If it's in your codebase, you should be able to explain it, defend it, and modify it on the spot. We will ask.

- **Over-engineer deliberately.** This is a small feature, but we want to see how you'd structure something larger. Show us your approach to separation of concerns, state management, API design, and error handling. If you'd normally cut a corner on a 200-row dataset, don't — pretend this is 200,000 rows.

- **The CSV is intentionally imperfect.** Part of the job is figuring out what's wrong and deciding how to handle it. Don't just skip bad rows — think about what a user would want to happen.

- **Commit history matters.** Work in logical commits. We want to see how you break down work, not just the end result.

- **Be ready to talk about trade-offs.** Why this state management approach? Why this chart library? Why did you structure the API this way? What would you change with more time?

---

## Deliverables

1. Working application (should run with the instructions above)
2. Your code, committed with a clear history
3. A brief `DECISIONS.md` explaining:
   - Key architectural decisions and why
   - What data quality issues you found and how you handled them
   - What you'd do differently with more time
   - Any trade-offs you made and why
