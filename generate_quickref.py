"""Generate a short cheat-sheet PDF of ClauseGuard tech stack, models, and architecture."""

from fpdf import FPDF

class CheatSheet(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)

    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 7)
            self.set_text_color(120,120,120)
            self.cell(0, 6, 'ClauseGuard - Quick Reference', align='R', new_x="LMARGIN", new_y="NEXT")

    def h1(self, text):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(20,60,120)
        self.ln(3)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(20,60,120)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def h2(self, text):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(40,80,140)
        self.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def kv(self, key, val):
        self.set_font('Helvetica', 'B', 8.5)
        self.set_text_color(60,60,60)
        w = self.get_string_width(key+': ')
        self.cell(w, 5, key+': ')
        self.set_font('Helvetica', '', 8.5)
        self.set_text_color(30,30,30)
        self.multi_cell(0, 5, val)
        self.ln(0.5)

    def bullet(self, text):
        self.set_font('Helvetica', '', 8.5)
        self.set_text_color(30,30,30)
        x = self.get_x()
        self.cell(4, 5, '-')
        self.multi_cell(0, 5, text)
        self.ln(0.3)


def build():
    pdf = CheatSheet()

    # --- Slide 1: Title ---
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font('Helvetica', 'B', 22)
    pdf.set_text_color(20,60,120)
    pdf.cell(0, 12, 'ClauseGuard', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(80,80,80)
    pdf.cell(0, 8, 'Finance Agreement Analyzer - Quick Reference', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(30)
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(140,140,140)
    pdf.cell(0, 5, 'All key technologies, models, and architecture in one page.', align='C', new_x="LMARGIN", new_y="NEXT")

    # --- Slide 2: Architecture & Tech Stack ---
    pdf.add_page()
    pdf.h1('1. Architecture')

    pdf.kv('Pattern', '3-tier: React Frontend -> FastAPI Backend -> MongoDB Atlas')
    pdf.kv('Frontend Port', 'localhost:3000')
    pdf.kv('Backend Port', 'localhost:8002 (port 8001 has zombie listener, do not use)')
    pdf.kv('Auth', 'JWT in httpOnly cookie (XSS-safe) + Bearer header fallback')
    pdf.kv('Rate Limiting', '60 req/min per IP via slowapi')
    pdf.kv('Server', 'Uvicorn ASGI, async everywhere (Motor, httpx)')

    pdf.h1('2. Frontend Tech Stack')
    pdf.bullet('React 19 + React Router v7 + CRACO (CRA override)')
    pdf.bullet('Tailwind CSS v3 + shadcn/ui (40+ primitives: Button, Card, Tabs, Dialog, Badge, Table...)')
    pdf.bullet('Zustand v5 for state management (3 stores: analysis, theme, auth)')
    pdf.bullet('Axios with withCredentials:true for API calls')
    pdf.bullet('react-pdf for PDF viewing, Recharts for risk gauge, react-dropzone for upload')
    pdf.bullet('react-hook-form + Zod for form validation, framer-motion for animations')
    pdf.bullet('sonner for toasts, lucide-react for icons, date-fns for dates')
    pdf.bullet('react-markdown for chat message rendering')

    pdf.h1('3. Backend Tech Stack')
    pdf.bullet('FastAPI (Python 3.12) with async endpoints')
    pdf.bullet('MongoDB Atlas (cloud) via Motor async driver - Database: finance_analyzer')
    pdf.bullet('ChromaDB (persistent) - vector store, HNSW index, cosine similarity')
    pdf.bullet('sentence-transformers (all-MiniLM-L6-v2, 384-dim embeddings, 80MB model)')
    pdf.bullet('spaCy en_core_web_sm for sentence-aware text chunking')
    pdf.bullet('PyMuPDF (fitz) for PDF text extraction')
    pdf.bullet('scikit-learn for all 3 ML models')
    pdf.bullet('PyJWT + bcrypt for auth, slowapi for rate limiting')

    pdf.h1('4. LLM Integration')
    pdf.bullet('Provider: Groq API (OpenAI-compatible SDK)')
    pdf.bullet('Model: llama-3.1-8b-instant (was llama-3.3-70b-versatile, switched for cost)')
    pdf.bullet('Base URL: https://api.groq.com/openai/v1')
    pdf.bullet('Timeout: 15 seconds, Temperature: 0.2')
    pdf.bullet('Groq free tier: 6,000 TPM, 100,000 TPD')
    pdf.bullet('Fallback chain: LLM -> Keyword Heuristic -> ML Chunks -> Hardcoded defaults')

    # --- Slide 3: Models & Database ---
    pdf.add_page()
    pdf.h1('5. Three ML Models (scikit-learn)')

    pdf.h2('5a. Document Type Classifier (SVM)')
    pdf.bullet('Algorithm: SVC linear kernel, probability=True')
    pdf.bullet('Pipeline: TF-IDF (ngram 1-2, max_features=1000) -> SVM')
    pdf.bullet('Training: 60 samples (20 loan, 20 lease, 20 credit_card)')
    pdf.bullet('Metrics: Accuracy 91.7%, CV mean 95.0%')
    pdf.bullet('Classes: loan, lease, credit_card')

    pdf.h2('5b. Clause Classifier (Naive Bayes)')
    pdf.bullet('Algorithm: MultinomialNB, alpha=0.1')
    pdf.bullet('Pipeline: TF-IDF (ngram 1-3, max_features=2000) -> Naive Bayes')
    pdf.bullet('Training: 90 samples (45 harmful, 45 beneficial)')
    pdf.bullet('Metrics: Accuracy 66.7%, CV mean 73.3%')
    pdf.bullet('Classes: harmful, beneficial')
    pdf.bullet('Precision: harmful=80%, beneficial=61.5% | Recall: harmful=44.4%, beneficial=88.9%')

    pdf.h2('5c. Risk Scorer (Random Forest)')
    pdf.bullet('Algorithm: RandomForestRegressor, 100 trees, max_depth=10')
    pdf.bullet('Pipeline: TF-IDF (ngram 1-2, max_features=1500) -> Random Forest')
    pdf.bullet('Training: 44 samples with risk scores (0-10 scale)')
    pdf.bullet('Metrics: RMSE 2.35, R2 0.449')
    pdf.bullet('Output: 0-3=LOW/Safe, 4-6=MEDIUM/Negotiate, 7-10=HIGH/Walk Away')

    pdf.h1('6. Database (MongoDB Atlas)')
    pdf.kv('Cluster', 'clausegaurd (MongoDB Atlas, cloud-hosted)')
    pdf.kv('Database Name', 'finance_analyzer')
    pdf.kv('Connection', 'mongodb+srv://...@clausegaurd.8ygocie.mongodb.net/ with TLS')

    pdf.h2('Collections')
    pdf.bullet('users: user_id, email, name, password_hash (bcrypt), picture, auth_provider, created_at')
    pdf.bullet('documents: document_id, user_id, filename, file_size, content_hash (SHA-256), page_count, extracted_text, document_type, status, created_at, analyzed_at')
    pdf.bullet('analyses: analysis_id, document_id, overall_risk_score, overall_rating, recommendation, summary, clauses[], checklist[], questions_for_lender[], alternatives_if_refused[], created_at')

    pdf.h1('7. RAG Pipeline')
    pdf.bullet('Chunking: spaCy sentence-aware, 1000 chars per chunk, 200 overlap, min 300')
    pdf.bullet('Embedding: all-MiniLM-L6-v2 -> 384-dim vector per chunk')
    pdf.bullet('Storage: ChromaDB persistent, collection doc_{document_id}, cosine HNSW index')
    pdf.bullet('Retrieval: Top-5 chunks by cosine similarity')
    pdf.bullet('Generation: Context + query -> Groq Llama 3.1 -> grounded answer in markdown')

    # --- Slide 4: Endpoints & Notes ---
    pdf.add_page()
    pdf.h1('8. API Endpoints')

    pdf.h2('Auth (/api/auth)')
    pdf.bullet('POST /register, POST /login, POST /session (Google OAuth)')
    pdf.bullet('GET /me (session validation), POST /logout')

    pdf.h2('Upload (/api/upload)')
    pdf.bullet('POST /upload (multipart PDF, max 50MB), GET /{id}/file')

    pdf.h2('Analysis (/api/analyze)')
    pdf.bullet('POST /analyze (run pipeline), GET /{id} (cached result)')
    pdf.bullet('GET /documents/list, DELETE /{id}')

    pdf.h2('Chat (/api/chat)')
    pdf.bullet('POST /chat (RAG Q&A), GET /search (semantic search)')

    pdf.h2('ML (/api/ml)')
    pdf.bullet('POST /train, GET /metrics, POST /classify/clause')
    pdf.bullet('POST /risk-score, POST /classify/document-type')

    pdf.h1('9. Analysis Pipeline (5 Steps)')
    pdf.bullet('Step 1 - Upload: PDF extracted (PyMuPDF), hashed (SHA-256), classified (SVM), chunked (spaCy), embedded (all-MiniLM), stored (ChromaDB)')
    pdf.bullet('Step 2 - ML Scoring: Keyword heuristic (37 harmful vs 20 beneficial words) + Random Forest risk score, override if ML is uncertain (5.5-6.5)')
    pdf.bullet('Step 3 - LLM Doc Analysis: 4000 chars -> Groq -> JSON with risk_score, rating, recommendation, summary, checklist, questions, alternatives')
    pdf.bullet('Step 4 - LLM Clause Analysis: 3000 chars -> Groq -> JSON array of clause objects with risk levels + negotiation suggestions. ML enrichment via Naive Bayes.')
    pdf.bullet('Step 5 - Merge: Blend LLM + ML scores, override generic LLM scores (5-7) with heuristic. ML fallback if LLM unavailable (timeout 15s).')

    pdf.h1('10. Key Gotchas & Decisions')
    pdf.bullet('Port 8001 has zombie PID 10280 (cannot kill without admin/reboot) - use port 8002')
    pdf.bullet('ML model defaults to ~6.1 for out-of-vocabulary text (44 samples too small) - keyword heuristic replaces it')
    pdf.bullet('Text truncated to 4000/3000/2000 chars for LLM calls to fit Groq 6000 TPM limit')
    pdf.bullet('.venv in root is INCOMPLETE - use backend\\venv\\')
    pdf.bullet('tlsInsecure=True conflicts with URI tlsAllowInvalidCertificates=true - never add both')
    pdf.bullet('Clause text must be clean English, not raw JSON - backend strips JSON field boundaries')
    pdf.bullet('JWT secret, MongoDB URL, Groq API key, Google OAuth URL are all exposed in conversation history - DO NOT commit to git')

    pdf.h1('11. Model Performance Summary')
    pdf.set_font('Courier', '', 8)
    pdf.set_text_color(30,30,30)
    pdf.cell(0, 5, '  Model                  Algorithm       Accuracy/CV    Data Size', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, '  --------------------   --------------  ------------   ---------', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, '  Document Classifier    SVM (linear)    91.7% / 95.0%   60 samples', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, '  Clause Classifier      Naive Bayes     66.7% / 73.3%   90 samples', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, '  Risk Scorer           Random Forest    RMSE 2.35       44 samples', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font('Helvetica', 'I', 8)
    pdf.set_text_color(100,100,100)
    pdf.cell(0, 4, 'All models limited by small training data. Would benefit from more labeled samples.', new_x="LMARGIN", new_y="NEXT")

    output = 'ClauseGuard_Quick_Reference.pdf'
    pdf.output(output)
    print(f'Generated: {output}')

if __name__ == '__main__':
    build()
