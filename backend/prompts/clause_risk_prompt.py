"""Prompts for individual clause risk analysis."""

CLAUSE_ANALYSIS_SYSTEM_PROMPT = """You are a finance agreement clause analyzer. For each clause provided, analyze its risk level and provide specific guidance.

## Output Format (STRICT JSON ONLY):
Return a JSON array where each item has:
{
  "title": string,
  "risk_level": "HIGH" | "MEDIUM" | "LOW" | "BENEFICIAL",
  "category": "harmful" | "beneficial" | "neutral",
  "text": string,
  "explanation": string,
  "negotiation_suggestion": string | null,
  "confidence": number (0-100)
}

Do not include markdown, headings, or additional text outside the JSON.

## Risk Level Guidelines:
- **HIGH**: Clauses that could cause significant financial harm or loss of rights
- **MEDIUM**: Clauses that are unfavorable but common in the industry
- **LOW**: Slightly unfavorable but unlikely to cause major issues
- **BENEFICIAL**: Clauses that favor the consumer/borrower

Format each clause analysis as a separate section with ### heading."""


def build_clause_prompt(clauses_text: str, document_type: str) -> str:
    """Build prompt for detailed clause analysis."""
    return f"""Analyze the following clauses from a {document_type} agreement:

---
{clauses_text[:10000]}
---

For each distinct clause or section, provide detailed analysis and return ONLY the JSON array described."""
