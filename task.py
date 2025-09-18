from crewai import Task

from agents import financial_analyst, verifier
from tools import search_tool, FinancialDocumentTool

analyze_financial_document = Task(
    description=(
        "Analyze the uploaded financial PDF and address the user's query: {query}.\n"
        "- Extract factual metrics and key sections from the document.\n"
        "- Avoid speculation; cite from the document text.\n"
        "- If information is missing, state the limitation clearly.\n"
        "- Do not provide personalized financial advice."
    ),
    expected_output=(
        "Structured analysis including: Summary, Key Figures, Notable Changes, Risks/Uncertainties, and Sources (with quoted snippets)."
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    async_execution=False,
)

investment_analysis = Task(
    description=(
        "From the document, derive neutral implications relevant to the user's query: {query}.\n"
        "- Provide scenario-based considerations (bull/base/bear) with assumptions.\n"
        "- Reference specific passages or figures when making points.\n"
        "- Include a disclaimer that this is not investment advice."
    ),
    expected_output=(
        "Bullet list of considerations split into scenarios, each with cited sources and assumptions."
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    async_execution=False,
)

risk_assessment = Task(
    description=(
        "Identify material risks and uncertainties mentioned or implied in the document, relevant to {query}.\n"
        "- Group risks by category (market, operational, regulatory, financial).\n"
        "- Cite supporting excerpts. Avoid sensational language."
    ),
    expected_output=(
        "Categorized risk list with brief descriptions and cited document excerpts."
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

verification = Task(
    description=(
        "Validate the uploaded file is a financial document and summarize structure (sections/pages).\n"
        "- If not a financial document, state that clearly."
    ),
    expected_output=(
        "Short validation note and brief structure summary with any detected key sections."
    ),
    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)