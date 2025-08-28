import os
from templates.templates import template_for_validation

from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.schema.runnable import RunnableBranch
from langchain.schema.output_parser import StrOutputParser
from langchain_gigachat import GigaChat

def validate_reply(reply: str):
    load_dotenv()

    GIGACHAT_API_KEY = os.getenv("GIGACHAT_API_KEY")

    llm = GigaChat(
        credentials=GIGACHAT_API_KEY,
        verify_ssl_certs=False
    )

    validation_prompt = PromptTemplate(input_variables=["reply"], template=template_for_validation)
    validation_chain = validation_prompt | llm | StrOutputParser()
    response = validation_chain.invoke({"reply": reply})
    return response
