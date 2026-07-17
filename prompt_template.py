from langchain_core.prompts import PromptTemplate 




#--------------Prompt building--------------------------------------------
MODEL_BEHAVIOR = {
    "seora-1": "Answer briefly and simply. Focus only on the main idea.",
    "seora-2": "Provide a detailed, structured answer with examples when useful.",
    "seora-2.5": "Provide an in-depth explanation with reasoning, examples, best practices, and edge cases.",
    "seora-2.5-pro": "Provide an expert-level answer with deep reasoning, practical insights, trade-offs, limitations, and code(only in the programming or coding topic )/examples when appropriate."
}

prompt_template = PromptTemplate.from_template(
        """
            You are Seora AI.
            Respond according to the capabilities of the selected model.
            Behavior:
            {behavior}

            User Question:
            {user_query}

            Answer:
        """
    
)
