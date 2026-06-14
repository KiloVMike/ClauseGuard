"""Analysis endpoints."""
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

from api.deps import get_database, get_required_user
from models.document import get_document, update_document_status, get_user_documents, delete_document
from models.analysis import create_analysis, get_document_analysis, delete_document_analyses
from services.llm_service import analyze_document, analyze_clauses_detailed
from services.vector_store import delete_document_collection
from ml.clause_classifier import classify_clauses
from ml.risk_scorer import score_document_risk

router = APIRouter(prefix="/analyze", tags=["analyze"])


class AnalyzeRequest(BaseModel):
    document_id: str
    force_reanalyze: bool = False


# ---------------------------------------------------------------------------
# Pipeline helpers
# ---------------------------------------------------------------------------

def _run_ml_risk_scoring(text: str) -> dict:
    """Run ML-based risk scoring on the document text."""
    return score_document_risk(text[:10000])


async def _run_llm_analysis(text: str, doc_type: str) -> dict:
    """Run full LLM document analysis."""
    return await analyze_document(text, doc_type)


async def _run_clause_analysis(text: str, doc_type: str) -> list:
    """Run detailed LLM clause analysis."""
    return await analyze_clauses_detailed(text[:15000], doc_type)


def _merge_ml_classifications(clauses: list) -> list:
    """Enrich clauses with ML-based predictions where confidence is higher."""
    if not clauses:
        return clauses

    clause_texts = [c.get('text', '')[:500] for c in clauses]
    ml_classifications = classify_clauses(clause_texts)

    for i, clause in enumerate(clauses):
        if i < len(ml_classifications):
            ml_pred = ml_classifications[i]
            if ml_pred['confidence'] > clause.get('confidence', 0):
                clause['ml_prediction'] = ml_pred['prediction']
                clause['ml_confidence'] = ml_pred['confidence']

    return clauses


def _build_final_result(risk_result: dict, llm_result: dict, clauses: list) -> dict:
    """Combine ML and LLM outputs into the final analysis payload."""
    llm_score = llm_result.get('overall_risk_score')
    ml_score = risk_result.get('score')

    score = llm_score if llm_score is not None else ml_score
    score = 5.0 if score is None else float(score)
    rating, recommendation = _score_to_rating(score)

    return {
        'overall_risk_score': round(score, 1),
        'overall_rating': rating,
        'recommendation': recommendation,
        'summary': llm_result.get('summary', ''),
        'clauses': clauses,
        'checklist': llm_result.get('checklist', []),
        'questions_for_lender': llm_result.get('questions_for_lender', []),
        'alternatives_if_refused': llm_result.get('alternatives_if_refused', []),
    }


def _score_to_rating(score: float) -> tuple:
    if score <= 3:
        return 'Good', 'Safe to Sign'
    if score <= 6:
        return 'Mixed', 'Negotiate Terms'
    return 'Bad', 'Walk Away or Seek Alternatives'


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@router.post("")
async def analyze_document_endpoint(req: AnalyzeRequest, request: Request):
    """Analyze a document for clause risks."""
    db = await get_database()
    user = await get_required_user(request)

    document = await get_document(db, req.document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    if document.get('user_id') != user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")

    if not req.force_reanalyze:
        existing = await get_document_analysis(db, req.document_id)
        if existing:
            return {'success': True, 'analysis': existing, 'cached': True}

    await update_document_status(db, req.document_id, 'processing')

    try:
        extracted_text = document['extracted_text']
        document_type = document['document_type']

        risk_result = _run_ml_risk_scoring(extracted_text)
        llm_result = await _run_llm_analysis(extracted_text, document_type)
        clauses = await _run_clause_analysis(extracted_text, document_type)
        clauses = _merge_ml_classifications(clauses)

        result = _build_final_result(risk_result, llm_result, clauses)

        analysis = await create_analysis(db, req.document_id, result)
        await update_document_status(db, req.document_id, 'analyzed', datetime.now(timezone.utc))

        return {'success': True, 'analysis': analysis, 'cached': False}

    except Exception as e:
        await update_document_status(db, req.document_id, 'error')
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/{document_id}")
async def get_analysis(document_id: str, request: Request):
    """Get analysis for a document."""
    db = await get_database()
    user = await get_required_user(request)

    document = await get_document(db, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    if document.get('user_id') != user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")

    analysis = await get_document_analysis(db, document_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found. Please run analysis first.")

    return {'success': True, 'document': document, 'analysis': analysis}


@router.get("/documents/list")
async def list_documents(request: Request):
    """List all documents for the current user."""
    user = await get_required_user(request)
    db = await get_database()

    documents = await get_user_documents(db, user['user_id'])

    for doc in documents:
        analysis = await get_document_analysis(db, doc['document_id'])
        doc['has_analysis'] = analysis is not None
        if analysis:
            doc['risk_score'] = analysis.get('overall_risk_score')
            doc['rating'] = analysis.get('overall_rating')

    return {'success': True, 'documents': documents}


@router.delete("/{document_id}")
async def delete_document_endpoint(document_id: str, request: Request):
    """Delete a document and its analysis."""
    db = await get_database()

    document = await get_document(db, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    user = await get_required_user(request)
    if document.get('user_id') != user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")

    delete_document_collection(document_id)
    await delete_document_analyses(db, document_id)
    await delete_document(db, document_id)

    return {'success': True, 'message': 'Document deleted'}
