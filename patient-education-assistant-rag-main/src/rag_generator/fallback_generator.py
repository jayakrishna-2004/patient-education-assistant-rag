from typing import List
from src.rag_generator.schemas import PatientGuideline
from src.guideline_retriever.schemas import RetrievedChunk
from src.condition_extractor.schemas import Condition


def build_fallback_guideline(
    conditions: List[Condition], chunks: List[RetrievedChunk]
) -> PatientGuideline:
    names = ", ".join(c.name for c in conditions) if conditions else "your condition"
    summary = f"A simple plan for {names} should begin with medical review and follow the guidance of a clinician."
    dos = ["Keep follow-up appointments", "Take medicines exactly as prescribed"]
    donts = ["Do not stop treatment early", "Do not share medicines with others"]
    references = [f"WHO {c.source_file}" for c in chunks[:2]]
    return PatientGuideline(summary=summary, dos=dos, donts=donts, references=references)
