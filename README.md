# AI Smart Listing Extractor
 
Industrial machinery listings are usually written as messy free text. I built this small Flask app to turn them into clean JSON using Google's Gemini API.
 
You paste in a listing, and it pulls out the year, price, location and condition. It also converts prices like "12.5 Lakhs" into a number in INR, tells you what's missing, and gives the listing a completeness score. If the text isn't about machinery at all, it flags that too.
 
## Built with
 
Python, Flask, Gemini API, Pydantic, and plain HTML/CSS/JavaScript for the frontend.
 
## Running it locally
 
```bash
git clone https://github.com/UdayvirPb26/AI-Smart-Listing-Extractor
cd AI-Smart-Listing-Extractor
 
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
 
pip install -r requirements.txt
```
 
Create a `.env` file in the project root and add your key (you can get one from [Google AI Studio](https://aistudio.google.com/apikey)):
 
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
 
Then start the app:
 
```bash
python3 app.py
```
 
and open http://127.0.0.1:5050/
 
## API
 
There's one endpoint, `POST /api/analyze`.
 
Request:
 
```json
{
  "text": "Used 2019 Tata 50-Ton Hydraulic Press in Ludhiana, good condition, price 12.5 Lakhs"
}
```
 
Response:
 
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
 
## How scoring works
 
Year, price, location and condition are worth 25 points each, so a listing with all four gets 100.
 
## Error handling
 
- Text shorter than 10 characters returns a 400.
- Gemini's output is checked with Pydantic, and anything invalid is rejected.
- API failures return a proper error response.
- The API key stays in `.env`, which isn't committed.
 
## Testing
 
I tested the backend manually with three cases:
 
- A complete listing: all fields extracted, score 100
- An incomplete listing: missing fields listed, score 25
- Unrelated text: fields set to null, score 0, marked as not relevant
 