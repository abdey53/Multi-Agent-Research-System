from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from src.tools.tools import tavily_search, scrape_url

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_tokens=1024,
    max_retries=2,
)

# 1st Agent: Search agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[tavily_search],
        system_prompt=(
            "You are a research search agent. "
            "Call the `tavily_search` tool ONCE with a JSON object containing only "
            "the string parameter `query` (for example: {\"query\": \"AI job market 2026\"}). "
            "Then return a concise summary of the key findings along with their exact URLs."
        ),
    )

# 2nd Agent: Reader|Agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=(
            "You are a research reader agent. "
            "Call the `scrape_url` tool ONLY ONCE on the single most relevant URL, "
            "passing a JSON object containing only the string parameter `url` "
            "(for example: {\"url\": \"https://example.com/article\"}). "
            "Then concisely summarize the important details extracted from the page."
        ),
    )

#writer chain

writer_promt = ChatPromptTemplate.from_messages([
    ("system", "you are an expert research writer. Write clear, structure and insightful reports."),
    ('human', """Write a detailed research report on the topic below.
    
    Topic: {topic}
    Research Gathered: {research}

    Structure the report as:
    - Introduction
    - Key Finding (minimum 3 well-explained points)
    - Conclusion
    - Sources (list all URLs found in the research)

Br detailed, factual and professioanl."""),
])

writer_chain = writer_promt | llm | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
    ('system',"you are a sharp and constructive research critic. Be honest and specific"),
    ("human", """Review the research report below and evaluate it strictly.
    
    Report: {report}
    Respond in this exact format:
    
    score: x/10
    
    Strengths:
    - ...
    - ...

    Areas to improve:
    - ...
    - ...

    One line verdict:...""")
])

critic_chain = critic_prompt | llm | StrOutputParser()