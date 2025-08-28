import os

from templates.templates import *
from validate_reply import validate_reply
from interaction_with_db.creating_db import creating_of_db
from interaction_with_db.getting_feedback import feedback, get_the_feedback

from dotenv import load_dotenv
from langchain_gigachat import GigaChat
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableBranch


def main():
    load_dotenv()

    GIGACHAT_API_KEY = os.getenv("GIGACHAT_API_KEY")

    llm = GigaChat(
        credentials=GIGACHAT_API_KEY,
        verify_ssl_certs=False
    )

    prompt_for_classification = PromptTemplate(input_variables=["feedback"], template=template_for_classifying_feedback)
    positive_prompt = PromptTemplate(input_variables=["feedback"], template=positive_template)
    negative_prompt = PromptTemplate(input_variables=["feedback"], template=negative_template)
    neutral_prompt = PromptTemplate(input_variables=["feedback"], template=neutral_template)
    default_prompt = PromptTemplate(input_variables=["feedback"], template=default_template)

    branches_for_classification = RunnableBranch(
        (
            lambda x: 'позитивный' in x,
            positive_prompt | llm | StrOutputParser()
        ),
        (
            lambda x: 'негативный' in x,
            negative_prompt | llm | StrOutputParser()
        ),
        (
            lambda x: 'нейтральный' in x,
            neutral_prompt | llm | StrOutputParser()
        ),
        default_prompt | llm | StrOutputParser()
    )

    # Классификация отзывов
    classification_chain = prompt_for_classification | llm | StrOutputParser()
    general_chain = classification_chain | branches_for_classification
    # Формирование ответа
    reply = general_chain.invoke({"feedback": feedback})

    if validate_reply(reply) == "одобрен": # Валидациия ответа на отзыв
        # Здесь будет логика для выгрузки ответа на отзыв на определенный сервис
        print(reply)
    else:
        print('Ответ был составлен некорректно')


if __name__ == "__main__":
    creating_of_db() # Вызов функции для создания базы данных
    get_the_feedback() # Вызов функции для получения отзыва
    main()
