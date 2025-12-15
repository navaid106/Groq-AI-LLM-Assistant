from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def get_llm_response(topic):
    prompt = PromptTemplate(
        input_variables=["topic"],
        template="Tell me about {topic} in 3 lines."
    )

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.5
    )

    parser = StrOutputParser()

    chain = prompt | llm | parser

    return chain.invoke({"topic": topic})
