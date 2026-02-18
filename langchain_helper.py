
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

GROQ_API_KEY = os.getenv("GROQ_API_KEY")



def generate_restaurant_name_and_items(cuisine):
    # Initialize the LLM
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

    # Prompt 1: Generate a Restaurant Name (Strict instruction for clean output)
    prompt_template_name = PromptTemplate(
        input_variables=['cuisine'],
        template="Suggest one fancy name for a {cuisine} restaurant. Return ONLY the name."
    )

    # Prompt 2: Generate Menu Items
    prompt_template_items = PromptTemplate(
        input_variables=['restaurant_name'],
        template="Suggest 5 popular food items for {restaurant_name}. Return them as a comma-separated list."
    )

    # Sequential execution: Pass output of step 1 to step 2
    name_chain = prompt_template_name | llm
    restaurant_name = name_chain.invoke({"cuisine": cuisine}).content.strip()

    menu_chain = prompt_template_items | llm
    menu_items = menu_chain.invoke({"restaurant_name": restaurant_name}).content.strip()

    return {
        'restaurant_name': restaurant_name,
        'menu_items': menu_items
    }