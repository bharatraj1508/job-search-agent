import time
from dotenv import load_dotenv

load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_core.messages import HumanMessage

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Welcome to Job Search Agent!\n")

    # Step 1: Ask for domains
    domains = input(
        "Enter the job domains (comma-separated, e.g. Langchain, Agentic AI, AI Engineer): "
    ).strip()
    if not domains:
        print("No domains provided. Exiting.")
        return

    # Step 2: Ask for location
    location = input(
        "Enter the preferred locations (comma-separated, e.g. Delhi, Noida, Gurugram): "
    ).strip()
    if not location:
        print("No location provided. Exiting.")
        return

    # Step 3: Ask for timeline
    timeline = input(
        "Enter the job posting timeline (e.g. last 24 hours, last 7 days, last 30 days): "
    ).strip()
    if not timeline:
        timeline = "last 24 hours"

    # Step 4: Confirm and run
    input(
        f"\nSearching for jobs in [{domains}] at [{location}] posted in [{timeline}]. Press Enter to search..."
    )

    prompt = (
        f"Grab 5 jobs in any of the domains of {domains} "
        f"from location {location}. "
        f"Grab the latest jobs posted in {timeline}."
    )

    print("\nSearching for jobs...")
    time.sleep(1)
    print(">> Selecting appropriate search tools...")
    time.sleep(1.5)
    print(">> Initializing AI agent...")
    time.sleep(1)
    print(">> Scanning job boards and career sites...")
    time.sleep(1.5)
    print(">> Analyzing results with AI...\n")
    time.sleep(1)

    result = agent.invoke({"messages": [HumanMessage(content=prompt)]})

    # Extract the final AI response message
    final_message = result["messages"][-1]
    print(final_message.content)


if __name__ == "__main__":
    main()
