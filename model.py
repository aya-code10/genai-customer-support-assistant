from langchain_ibm import ChatWatsonx
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

from config import (
    PARAMETERS,
    CREDENTIALS,
    LLAMA_MODEL_ID,
    GRANITE_MODEL_ID,
    MISTRAL_MODEL_ID
)


# Define JSON output structure
class AIResponse(BaseModel):
    summary: str = Field(
        description="Summary of the user's message"
    )
    sentiment: int = Field(
        ge=0, le=100,
        description="Sentiment score from 0 to 100"
    )
    response: str = Field(
        description="Suggested response to the user"
    )


# JSON output parser
json_parser = JsonOutputParser(
    pydantic_object=AIResponse
)


# Initialize AI models
def initialize_model(model_id):
    return ChatWatsonx(
        model_id=model_id,
        params=PARAMETERS,
        **CREDENTIALS
    )


llama_llm = initialize_model(LLAMA_MODEL_ID)
granite_llm = initialize_model(GRANITE_MODEL_ID)
mistral_llm = initialize_model(MISTRAL_MODEL_ID)


# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}\n{format_prompt}"),
    ("human", "{user_prompt}")
])


# AI response generation
def get_ai_response(model, system_prompt, user_prompt):
    chain = prompt | model | json_parser

    result = chain.invoke({
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "format_prompt": json_parser.get_format_instructions()
    })

    return AIResponse.model_validate(result).model_dump()


# Model-specific response functions
def llama_response(system_prompt, user_prompt):
    return get_ai_response(llama_llm, system_prompt, user_prompt)


def granite_response(system_prompt, user_prompt):
    return get_ai_response(granite_llm, system_prompt, user_prompt)


def mistral_response(system_prompt, user_prompt):
    return get_ai_response(mistral_llm, system_prompt, user_prompt)