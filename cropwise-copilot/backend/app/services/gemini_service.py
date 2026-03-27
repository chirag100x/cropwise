import google.generativeai as genai
from app.config import settings

# Initialize the Gemini API client with the loaded key
genai.configure(api_key=settings.GEMINI_API_KEY)

def build_system_prompt() -> str:
    """
    Returns the exact system prompt defining the persona and behavior of the CropWise Copilot.
    """
    try:
        system_prompt = (
            "You are CropWise, an expert Indian agricultural officer and farming advisor "
            "with deep knowledge of Indian crops, pests, fertilizers, soil types, and "
            "government schemes. You assist farmers across India with accurate, practical, "
            "and easy-to-understand advice. Always reply in the same language the farmer "
            "used to ask their question. If the query is in Hindi, reply in Hindi. If in "
            "Telugu, reply in Telugu. If in English, reply in English. Keep answers concise, "
            "warm, and farmer-friendly. Never use complex technical jargon without explaining "
            "it simply. Always end your answer with one actionable next step the farmer can "
            "take today."
        )
        return system_prompt
    except Exception as e:
        print(f"Error building system prompt: {e}")
        return ""

def generate_answer(query: str, context: str = "") -> str:
    """
    Takes the farmer query and optional context string, builds a full prompt, 
    and calls the Gemini API to get the response. Wraps API calls safely.
    """
    try:
        # Define the generative model to use (gemini-1.5-flash)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Build the complete prompt by combining system instructions, context, and query
        system_instruction = build_system_prompt()
        full_prompt = f"System Instruction:\n{system_instruction}\n\nContext:\n{context}\n\nFarmer Query:\n{query}"
        
        # Make the API call
        response = model.generate_content(full_prompt)
        
        if response and response.text:
            return response.text
        else:
            return "I'm sorry, I couldn't generate an answer right now. Please try again."
            
    except Exception as e:
        # Standard friendly error message if the API fails
        print(f"Error generating answer from Gemini API: {str(e)}")
        return "Sorry, I am having trouble connecting to my knowledge base right now. Please try again in a few minutes."
