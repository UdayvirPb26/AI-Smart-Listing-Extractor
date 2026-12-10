# AI Smart Listing Extractor

An AI-powered web application that extracts structured information from raw industrial machinery listings using Google's Gemini API.

The application converts unstructured listing descriptions into validated JSON, normalizes prices into Indian Rupees (INR), identifies missing information, and calculates a listing completeness score.

## Features

- **AI-powered extraction:** Extracts machinery listing information using Gemini.
- **Structured JSON output:** Uses Gemini's native JSON Schema output mode.
- **Runtime validation:** Uses Pydantic to validate the extracted information.
- **Price normalization:** Converts prices such as 12.5 Lakhs into ₹12,50,000.
- **Missing field detection:** Identifies unavailable listing information.
- **Completeness scoring:** Assigns a score based on four core listing fields.
- **Relevance detection:** Distinguishes machinery listings from unrelated text.
- **Simple web interface:** Allows users to submit listings and view extracted JSON.

## Technology Stack

**Backend**
- Python
- Flask
- Google Gemini API
- Pydantic

**Frontend**
- HTML
- CSS
- JavaScript

**Configuration**
- python-dotenv
- Environment variables

## Project Structure

```text
AI Smart Listing Extractor/
│
├── app.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Output Schema

The application returns the following fields:

| Field | Description |
|---|---|
| year | Manufacturing year |
| price_raw | Original price phrase |
| price_inr | Normalized price in INR |
| location | Listing location |
| condition | Machine condition |
| missing_fields | List of unavailable core fields |
| completeness_score | Listing completeness from 0–100 |
| is_relevant_listing | Whether the input describes a machinery listing |

### Completeness Score

The score is calculated using four core fields:

- Year: 25 points
- Price: 25 points
- Location: 25 points
- Condition: 25 points

Maximum score: 100.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/UdayvirPb26/AI-Smart-Listing-Extractor
cd AI-Smart-Listing-Extractor
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Run the application

```bash
python3 app.py
```

Open your browser:

```text
http://127.0.0.1:5050/
```

## API Endpoint

### POST /api/analyze

Accepts raw machinery listing text and returns structured JSON.

**Request:**

```json
{
  "text": "Used 2019 Tata 50-Ton Hydraulic Press in Ludhiana, good condition, price 12.5 Lakhs"
}
```

**Response:**

```json
{
  "year": "2019",
  "price_raw": "12.5 Lakhs",
  "price_inr": 1250000,
  "location": "Ludhiana",
  "condition": "good",
  "missing_fields": [],
  "completeness_score": 100,
  "is_relevant_listing": true
}
```

## Validation and Error Handling

- Inputs shorter than 10 characters return HTTP 400.
- Gemini responses are validated using the Pydantic model.
- Invalid AI responses are rejected before being returned.
- API failures are handled with appropriate error responses.
- API credentials are stored in environment variables and excluded from version control.

## Testing

The backend was manually tested with the following scenarios:

1. Complete machinery listing — all fields extracted and completeness score 100.
2. Incomplete machinery listing — missing fields identified and completeness score 25.
3. Irrelevant text — all extracted fields set to null, completeness score 0, and relevance set to false.



**Project:** AI Smart Listing Extractor
