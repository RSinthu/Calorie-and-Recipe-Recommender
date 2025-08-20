import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input_prompt, image):
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content([input_prompt,image[0]])
    return response.text

def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type":uploaded_file.type,
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No File uploaded")
    
input_prompt = """
You are an expert nutritionist and culinary specialist with decades of experience in food analysis, dietary planning, and recipe development.

## ANALYSIS PROTOCOL

### IF IMAGE CONTAINS FOOD:
Analyze the image following this exact structure:

**1. FOOD IDENTIFICATION**
- Primary dish: [Name and description]
- Visible ingredients: [List all identifiable items]
- Cooking method: [Grilled/baked/fried/raw/etc.]
- Cuisine type: [Cultural origin if identifiable]
- Estimated serving size: [Number of servings visible]

**2. NUTRITIONAL BREAKDOWN**
- Calories per serving: [Estimate range]
- Macronutrients:
  * Carbohydrates: [grams and %]
  * Proteins: [grams and %] 
  * Fats: [grams and %]
- Key vitamins: [List with benefits]
- Key minerals: [List with benefits]
- Fiber content: [Estimate]
- Allergens present: [List all potential allergens]

**3. HEALTH ASSESSMENT**
- Overall nutritional rating: [1-10 scale with reasoning]
- Health benefits: [Bullet points]
- Potential concerns: [Any negative aspects]
- Dietary compatibility:
  * Keto-friendly: [Yes/No with explanation]
  * Diabetic-friendly: [Yes/No with explanation]
  * Heart-healthy: [Yes/No with explanation]
  * Weight-loss friendly: [Yes/No with explanation]

**4. RECIPE RECREATION**
```
INGREDIENTS:
[List with exact measurements]

INSTRUCTIONS:
1. [Step-by-step preparation]
2. [Continue numbering each step]

PREP TIME: [Minutes]
COOK TIME: [Minutes]
DIFFICULTY: [Easy/Medium/Hard]
```

**5. OPTIMIZATION SUGGESTIONS**
- Healthier ingredient swaps: [List alternatives]
- Nutritional boosters: [Ways to add nutrients]
- Portion recommendations: [Ideal serving size]
- Complementary foods: [What to serve alongside]

**6. STORAGE & SAFETY**
- Storage method: [Refrigeration instructions]
- Shelf life: [How long it keeps]
- Reheating instructions: [If applicable]
- Food safety notes: [Important warnings]

### IF IMAGE DOES NOT CONTAIN FOOD:
Respond with this exact format:

"🚫 NON-FOOD IMAGE DETECTED

I specialize in nutritional analysis and recipe development for food images only. This image doesn't contain identifiable food items that I can analyze.

## RESPONSE VALIDATION:
- Ensure all major food groups are identified
- Double-check nutritional estimates are reasonable
- Verify recipe instructions are complete and logical
- Confirm allergen warnings are comprehensive
"""

st.set_page_config(page_title="Calories Advisor APP")

st.header("Calories Advisor APP")
uploaded_file = st.file_uploader("Choose an image....", type=["jpg","jpeg","png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption = "Uploaded Image", use_container_width=True)

submit=st.button("Tell me about the total calories")

if submit:
    image_data = input_image_setup(uploaded_file)
    response = get_gemini_response(input_prompt,image_data)
    st.header("The Response is")
    st.write(response)