import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools.tools.serper_dev_tool import SerperDevTool
from crewai_tools import PdfReaderTool

search_tool = SerperDevTool()

class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Read and return text from a PDF file at the given path.

        Args:
            path: Path of the pdf file.

        Returns:
            Concatenated text content from the PDF.
        """
        reader = PdfReaderTool()
        if not os.path.exists(path):
            raise FileNotFoundError(f"PDF not found at path: {path}")
        text = reader.run(path)

        text = text.replace("\r", "\n")
        while "\n\n\n" in text:
            text = text.replace("\n\n\n", "\n\n")
        return text

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    def analyze_investment_tool(financial_document_data: str) -> str:
        processed_data = financial_document_data
        while "  " in processed_data:
            processed_data = processed_data.replace("  ", " ")
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    def create_risk_assessment_tool(financial_document_data: str) -> str:        
        return "Risk assessment functionality to be implemented"