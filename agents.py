import os
from dotenv import load_dotenv
load_dotenv()


from crewai.agents import Agent

from tools import search_tool, FinancialDocumentTool

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Analyze the provided financial document and the user's query '{query}' to extract facts, key metrics, and actionable insights."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "An experienced sell-side analyst focused on careful reading of primary disclosures, conservative interpretation, and compliance-conscious communication."
    ),
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    max_iter=3,
    max_rpm=3,
    allow_delegation=False
)

verifier = Agent(
    role="Financial Document Verifier",
    goal=(
        "Verify the uploaded file is a financial document and summarize what sections and figures it contains."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "Former compliance reviewer who validates document types and flags missing or unclear information."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    max_iter=2,
    max_rpm=2,
    allow_delegation=False
)
investment_advisor = Agent(
    role="Investment Analysis Specialist",
    goal=(
        "Translate factual findings from the document into balanced, risk-aware considerations. Do not give personalized advice."
    ),
    verbose=True,
    backstory=(
        "Focuses on scenario analysis, valuation context, and clear communication without making unsupported claims."
    ),
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    max_iter=2,
    max_rpm=2,
    allow_delegation=False
)
risk_assessor = Agent(
    role="Risk Assessment Analyst",
    goal=(
        "Identify material risks, uncertainties, and assumptions found in the document. Provide balanced and non-alarmist assessment."
    ),
    verbose=True,
    backstory=(
        "Experienced in enterprise risk management and regulatory disclosures; emphasizes evidence-based analysis."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    max_iter=2,
    max_rpm=2,
    allow_delegation=False
)
