from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_core.output_parsers import StrOutputParser
import os
from config import OPENAI_API_KEY, CROP_TYPE

# Use Groq if no OpenAI key, but assume OpenAI
llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY, temperature=0.3)

prompt = PromptTemplate(
    input_variables=["weather", "rain_prob", "crop"],
    template="""
You are a smart farming assistant. Given weather forecast {weather}, rainfall probability {rain_prob}%, and crop {crop}, provide:
1. Key risks
2. Irrigation advice
3. Fertilizer/pesticide timing
4. Harvest readiness
Keep response concise, actionable, in simple English (suitable for voice).
"""
)

chain = LLMChain(llm=llm, prompt=prompt, output_parser=StrOutputParser())

def generate_advisory(forecast, rain_prob, crop=CROP_TYPE):
    """
    Generate AI farming advisory using LangChain + LLM.
    """
    weather_str = f"Next 7 days: {dict(list(forecast.items())[:3])}"  # First 3 days
    try:
        advisory = chain.run(weather=weather_str, rain_prob=rain_prob, crop=crop)
        return advisory.strip()
    except Exception as e:
        print(f"LLM error: {e}")
        return "Check weather app. Avoid heavy rain activities."

if __name__ == "__main__":
    print(generate_advisory({}, 60))

