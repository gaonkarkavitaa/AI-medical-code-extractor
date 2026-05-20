from pydantic import BaseModel


class AnalysisResponse(BaseModel):

    filename: str

    total_chunks: int

    ai_analysis: str