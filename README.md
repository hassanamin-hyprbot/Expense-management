# Agent 3 — Expense Management

Pulls vendor name, amount, date, and tax fields from receipts and scanned PDFs using the HyperAPI Extract API.

## Problem
Employees submit receipts in dozens of formats. Finance teams spend significant time manually keying in vendor names, amounts, dates, and tax codes — creating bottlenecks at month-end close.

## How it works

```
Receipt / Scan  →  Extract API  →  Structured JSON  →  ERP / Expense System
```

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your API key
Copy `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

Edit `.env`:
```
HYPERAPI_KEY=your_api_key_here
HYPERAPI_URL=https://apis.hyperbots.com
```

### 3. Run
```bash
python main.py
```

## API Used
| API | Endpoint | Cost |
|-----|----------|------|
| Extract | `/v1/extract` | $0.08/page |

## Input / Output
- **Input:** Receipt photos or scanned PDFs
- **Output:** Structured JSON with vendor, amount, date, GST/tax fields

## Impact
Eliminates manual data entry entirely. Dramatic reduction in duplicate claims and transcription errors.
