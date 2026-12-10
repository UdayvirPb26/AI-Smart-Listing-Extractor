
import os

from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from schemas import ListingAnalysis

load_dotenv()

app = Flask(__name__)

MODEL_NAME = "gemini-3.5-flash-lite"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze_listing():

    data = request.get_json(silent=True) or {}
    listing_text = data.get("text", "")

    # Validate user input
    if not isinstance(listing_text, str) or len(listing_text.strip()) < 10:
        return jsonify({
            "error": "Enter at least 10 characters."
        }), 400

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return jsonify({
            "error": "Gemini API key is not configured."
        }), 503

    system_instruction = """
    You are an expert industrial machinery listing extraction system.

    Extract information only from the user's listing text.

    Return the following fields:

    1. year: Manufacturing year as a string, or null.
    2. price_raw: Original price phrase exactly as written, or null.
    3. price_inr: Convert the price into Indian Rupees as an integer.
       Example: 12.5 Lakhs = 1250000.
       Example: 1.2 Cr = 12000000.
       If conversion is uncertain or no price exists, return null.
    4. location: Listing location, or null.
    5. condition: One of new, good, fair, needs_repair, or null.
    6. missing_fields: Names of missing core fields.
       Use "price" for a missing price.
       The allowed names are year, price, location, condition.
    7. completeness_score: 25 points for each available core field.
       Maximum 100.
    8. is_relevant_listing: True only if the text describes
       an actual machinery or industrial equipment listing.

    For irrelevant text:
    - Set all extracted fields to null.
    - Set missing_fields to all four core fields.
    - Set completeness_score to 0.
    - Set is_relevant_listing to false.

    Never invent missing information.
    Return only data matching the required JSON schema.
    """

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=listing_text,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=ListingAnalysis,
                temperature=0
            )
        )

        if not response.text:
            return jsonify({
                "error": "The AI returned an empty response."
            }), 502

        # Validate Gemini's response using Pydantic
        result = ListingAnalysis.model_validate_json(response.text)

        return jsonify(result.model_dump()), 200

    except ValidationError:
        app.logger.exception("Pydantic validation failed.")

        return jsonify({
            "error": "The AI returned data that failed validation."
        }), 502

    except Exception:
        app.logger.exception("Gemini API request failed.")

        return jsonify({
            "error": "Unable to analyze the listing right now. Please try again."
        }), 503


if __name__ == "__main__":
    app.run(debug=True, port=5050)
