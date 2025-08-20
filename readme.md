# Calorie and Recipe Recommender

A smart application that analyzes food images to provide detailed nutritional information, calorie estimates, recipe recreation, and dietary recommendations using Google's Gemini AI.

## Features

- **Food Identification**: Identifies dishes, ingredients, cooking methods, and cuisine type
- **Nutritional Analysis**: Provides detailed calorie and macronutrient breakdown
- **Health Assessment**: Rates the nutritional value and compatibility with various diets
- **Recipe Recreation**: Generates ingredient lists and cooking instructions
- **Optimization Suggestions**: Offers healthier alternatives and serving recommendations
- **Storage & Safety Tips**: Provides guidance on food storage and safety


## Installation

1. Clone this repository:
   ```
   git clone https://github.com/yourusername/calorie-recipe-recommender.git
   cd calorie-recipe-recommender
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your Google API key:
   ```
   GOOGLE_API_KEY = "your_google_api_key_here"
   ```

## How to Use

1. Run the Streamlit application:
   ```
   streamlit run main.py
   ```

2. Open your web browser and navigate to the provided local URL (typically http://localhost:8501)

3. Upload a food image using the file uploader

4. Click the "Tell me about the total calories" button

5. View the comprehensive analysis including:
   - Food identification
   - Nutritional breakdown
   - Health assessment
   - Recipe recreation
   - Optimization suggestions
   - Storage and safety tips

## Technologies Used

- **Streamlit**: For the web interface
- **Google Gemini AI**: For image analysis and content generation
- **Python**: Core programming language
- **PIL**: For image processing

## Getting a Google Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Create or sign in to your Google account
3. Navigate to the API keys section
4. Generate a new API key
5. Add this key to your `.env` file

## Limitations

- The calorie and nutritional estimates are approximations based on visual analysis
- Analysis accuracy may vary depending on image quality and food visibility
- Internet connection required for API access

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Google for providing the Gemini AI API
- Streamlit for the easy-to-use web framework


