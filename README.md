# Trade Opportunities API

## Overview

Trade Opportunities API is a FastAPI-based backend service that analyzes market opportunities for different sectors in India.
The API collects recent market news for a given sector and uses an LLM (Large Language Model) to generate a structured market analysis report in Markdown format.

This project demonstrates backend API development, data collection from web sources, AI-powered analysis, authentication, and rate limiting.

---

## Features

* FastAPI-based backend service
* Sector-based market analysis endpoint
* Real-time sector news collection
* AI-powered trade opportunity analysis
* Markdown report generation
* API Key authentication
* Rate limiting to prevent abuse
* Automatic API documentation via Swagger UI

---

## Project Structure

trade-opportunity-api
│
├── app
│   ├── main.py              # FastAPI application and endpoints
│   ├── ai_analysis.py       # LLM integration for analysis
│   ├── data_fetcher.py      # Collects sector news data
│   ├── auth.py              # API key authentication
│   └── rate_limiter.py      # Rate limiting configuration
│
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd trade-opportunity-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically provides interactive documentation.

Open in browser:

```
http://127.0.0.1:8000/docs
```

You can test all endpoints directly from this interface.

---

## API Endpoint

### Analyze Sector

```
GET /analyze/{sector}
```

Example:

```
/analyze/pharmaceuticals
```

This endpoint:

1. Collects recent news about the sector
2. Sends the data to an LLM for analysis
3. Generates a structured Markdown market report

---

## Authentication

The API uses **API Key authentication**.

Each request must include the header:

```
x-api-key: mysecurekey123
```

If the API key is missing or invalid, the request will return:

```
401 Unauthorized
```

---

## Rate Limiting

To prevent misuse, the API enforces rate limiting.

Limit:

```
5 requests per minute per user
```

If the limit is exceeded, the API returns:

```
429 Too Many Requests
```

---

## Example Response

Example output for `/analyze/pharmaceuticals`:

```
# Pharmaceutical Sector Analysis

## Sector Overview
The Indian pharmaceutical sector is one of the largest producers of generic medicines globally.

## Market Trends
Increasing demand for affordable healthcare and growing export markets.

## Trade Opportunities
Expansion into emerging markets and biotech innovation.

## Risks
Regulatory changes and supply chain disruptions.

## Conclusion
The sector shows strong growth potential with opportunities for domestic and global trade.
```

---

## Technologies Used

* Python
* FastAPI
* SlowAPI (Rate limiting)
* DuckDuckGo Search API
* LLM API (for analysis)
* Uvicorn ASGI server

---

## Author

Ayush

---

## Notes

This project was developed as part of a backend developer task to demonstrate:

* API development
* AI integration
* Data collection
* Security best practices

