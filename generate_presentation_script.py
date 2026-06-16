"""Generate PDF presentation script for ClauseGuard Finance Agreement Analyzer."""

from fpdf import FPDF
import textwrap

class PresentationPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=20)
        self.section_number = 0

    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, 'ClauseGuard - Finance Agreement Analyzer', align='L')
            self.cell(0, 8, f'Page {self.page_no()}', align='R', new_x="LMARGIN", new_y="NEXT")

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 7)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, 'Presentation Script - ClauseGuard Academic ML Project', align='C')

    def title_slide(self):
        self.add_page()
        self.ln(60)
        self.set_font('Helvetica', 'B', 28)
        self.set_text_color(20, 60, 120)
        self.cell(0, 15, 'ClauseGuard', align='C', new_x="LMARGIN", new_y="NEXT")
        self.set_font('Helvetica', '', 16)
        self.set_text_color(60, 60, 60)
        self.cell(0, 12, 'Finance Agreement Analyzer', align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(10)
        self.set_font('Helvetica', 'I', 11)
        self.cell(0, 8, 'An AI-Powered Document Analysis System Using Machine Learning', align='C', new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 8, 'and Retrieval-Augmented Generation', align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(20)
        self.set_font('Helvetica', '', 11)
        self.set_text_color(80, 80, 80)
        self.cell(0, 8, 'Academic ML Project - Presentation Script', align='C', new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 8, '2026', align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(30)
        self.set_font('Helvetica', 'I', 9)
        self.set_text_color(140, 140, 140)
        self.cell(0, 6, 'This document serves as a comprehensive script for project presentation.', align='C', new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 6, 'Each section corresponds to a presentation slide with detailed talking points.', align='C', new_x="LMARGIN", new_y="NEXT")

    def section_heading(self, text):
        self.section_number += 1
        self.set_font('Helvetica', 'B', 18)
        self.set_text_color(20, 60, 120)
        self.ln(4)
        self.cell(0, 10, f'{self.section_number}. {text}', new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(20, 60, 120)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sub_heading(self, text):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(40, 80, 140)
        self.ln(2)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet(self, text, indent=0):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(5, 5.5, '-')
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def code_block(self, text):
        self.set_font('Courier', '', 8.5)
        self.set_fill_color(240, 240, 242)
        self.set_text_color(40, 40, 50)
        lines = text.split('\n')
        for line in lines:
            self.cell(0, 4.5, '  ' + line, new_x="LMARGIN", new_y="NEXT", fill=True)
        self.ln(2)

    def talking_point(self, text):
        self.set_font('Helvetica', 'I', 10)
        self.set_text_color(60, 80, 120)
        self.set_fill_color(235, 240, 250)
        self.multi_cell(0, 5.5, text, fill=True)
        self.ln(2)

    def note_box(self, text):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(100, 60, 20)
        self.set_fill_color(255, 248, 230)
        self.set_draw_color(200, 170, 100)
        y_before = self.get_y()
        self.set_x(15)
        self.multi_cell(180, 5, text, fill=True, border=1)
        self.ln(3)


def build_pdf():
    pdf = PresentationPDF()

    # ===== TITLE SLIDE =====
    pdf.title_slide()

    # ===== 1. PROJECT OVERVIEW =====
    pdf.section_heading('Project Overview')
    pdf.body_text(
        'ClauseGuard is a production-grade web application that analyzes finance agreements '
        'using a combination of traditional machine learning classifiers and modern Retrieval-Augmented '
        'Generation (RAG) techniques. The system accepts PDF documents containing loan agreements, '
        'lease contracts, and credit card terms, automatically extracts text, classifies document types, '
        'identifies potentially harmful and beneficial clauses, generates an overall risk score, and '
        'provides an interactive chat interface for document-specific queries.'
    )
    pdf.talking_point(
        'Presenter: "Our project, ClauseGuard, is an AI-powered system that helps consumers understand '
        'complex financial agreements. It combines three ML models with a large language model to '
        'analyze PDF contracts, identify risky clauses, and provide actionable recommendations."'
    )

    pdf.sub_heading('Problem Statement')
    pdf.body_text(
        'Financial agreements are complex legal documents that often contain clauses disadvantageous to consumers. '
        'Terms such as hidden fees, penalty rates, automatic renewal provisions, and waived consumer rights are '
        'frequently embedded in dense legal language. The average consumer lacks the legal expertise to identify '
        'these potentially harmful terms, leading to uninformed financial decisions.'
    )

    pdf.sub_heading('Key Objectives')
    pdf.bullet('Extract and process text from finance agreement PDFs using PyMuPDF')
    pdf.bullet('Automatically classify document types as loan, lease, or credit card')
    pdf.bullet('Identify and categorize individual clauses as harmful or beneficial')
    pdf.bullet('Generate an overall risk score on a 0-10 scale for the document')
    pdf.bullet('Provide context-aware answers to user questions via RAG-based chat')
    pdf.bullet('Deliver actionable negotiation suggestions for each clause')

    # ===== 2. SYSTEM ARCHITECTURE =====
    pdf.section_heading('System Architecture')
    pdf.body_text(
        'The system follows a three-tier architecture: a React frontend communicates with a FastAPI backend, '
        'which orchestrates ML models, LLM analysis, vector storage, and a MongoDB database. The architecture '
        'is designed for modularity, with each component handling a specific responsibility.'
    )
    pdf.talking_point(
        'Presenter: "Let me walk through the architecture. A React frontend sends HTTP requests to a FastAPI '
        'backend. The backend orchestrates three ML models built with scikit-learn, a ChromaDB vector store for '
        'semantic search, and an LLM provider - in our case, Groq running Llama 3.1. All data is persisted in '
        'MongoDB Atlas."'
    )

    pdf.sub_heading('Architecture Diagram (Text Representation)')
    pdf.code_block(
        '  User Browser (React + Tailwind)'
    )
    pdf.code_block(
        '        |  HTTP (localhost:8002)'
    )
    pdf.code_block(
        '  FastAPI Backend Server'
    )
    pdf.code_block(
        '    |--- MongoDB Atlas (Motor async driver)'
    )
    pdf.code_block(
        '    |--- ChromaDB (vector store, persistent)'
    )
    pdf.code_block(
        '    |--- ML Models (scikit-learn trained pipelines)'
    )
    pdf.code_block(
        '    |--- LLM Provider (Groq - Llama 3.1 8B Instant)'
    )
    pdf.code_block(
        '    |--- RAG Pipeline (embeddings + retrieval)'
    )

    pdf.note_box(
        'NOTE: The system was originally designed for OpenAI GPT-4 but uses Groq (Llama 3.1 8B) for '
        'cost efficiency. The backend runs on port 8002, and the frontend on port 3000.'
    )

    # ===== 3. TECH STACK =====
    pdf.section_heading('Technology Stack')

    pdf.sub_heading('Frontend')
    pdf.bullet('React 19 with React Router v7 for client-side routing')
    pdf.bullet('Tailwind CSS v3 + shadcn/ui primitives (40+ accessible components)')
    pdf.bullet('Zustand v5 for lightweight state management with localStorage persistence')
    pdf.bullet('Axios for HTTP communication with the backend')
    pdf.bullet('react-pdf (pdfjs-dist) for in-browser PDF rendering')
    pdf.bullet('Recharts for the risk score gauge visualization')
    pdf.bullet('Framer Motion for animations')
    pdf.bullet('react-dropzone for drag-and-drop file upload')
    pdf.bullet('react-hook-form + Zod for form validation')
    pdf.bullet('CRACO to override Create React App webpack config')

    pdf.sub_heading('Backend')
    pdf.bullet('FastAPI with async support (Uvicorn ASGI server)')
    pdf.bullet('MongoDB Atlas via Motor (async Python driver)')
    pdf.bullet('PyMuPDF (fitz) for PDF text extraction')
    pdf.bullet('sentence-transformers (all-MiniLM-L6-v2, 384-dim embeddings)')
    pdf.bullet('ChromaDB (persistent vector database, HNSW index, cosine similarity)')
    pdf.bullet('scikit-learn (RandomForest, MultinomialNB, SVC) for ML models')
    pdf.bullet('spaCy (en_core_web_sm) for sentence-aware text chunking')
    pdf.bullet('OpenAI Python SDK (compatible with Groq API)')
    pdf.bullet('PyJWT + bcrypt for authentication')
    pdf.bullet('slowapi for rate limiting (60 req/min default)')

    pdf.talking_point(
        'Presenter: "For the frontend, we chose React with Tailwind CSS and shadcn/ui for rapid development '
        'of accessible components. Zustand keeps state management simple. On the backend, FastAPI gives us '
        'async performance. We use MongoDB Atlas for document storage, ChromaDB as our vector database for '
        'semantic search, and scikit-learn for our three ML models."'
    )

    # ===== 4. ML MODELS =====
    pdf.section_heading('Machine Learning Models')
    pdf.body_text(
        'The system uses three specialized scikit-learn models, each trained on manually labeled data. '
        'All models follow the TF-IDF + classifier pattern and are persisted as joblib files for fast loading. '
        'Models are pre-loaded at server startup and retrainable via the ML Dashboard UI.'
    )

    pdf.sub_heading('Model 1: Document Type Classifier')
    pdf.body_text(
        'Purpose: Automatically identify whether an uploaded document is a loan agreement, lease contract, '
        'or credit card terms.'
    )
    pdf.bullet('Algorithm: Support Vector Machine (SVC) with linear kernel')
    pdf.bullet('TF-IDF features: Unigrams + bigrams, max 1000 features, English stop words removed')
    pdf.bullet('Training data: 60 samples (20 loan, 20 lease, 20 credit card), hardcoded')
    pdf.bullet('Train/test split: 80/20 stratified (48 train, 12 test)')
    pdf.bullet('Accuracy: 91.7% | Cross-validation mean: 95.0%')
    pdf.bullet('Per-class F1: credit_card=1.0, lease=0.889, loan=0.857')
    pdf.code_block(
        'Pipeline: TfidfVectorizer(ngram_range=(1,2), max_features=1000, stop_words="english")\n'
        '         -> SVC(kernel="linear", probability=True, random_state=42)'
    )

    pdf.sub_heading('Model 2: Clause Classifier')
    pdf.body_text(
        'Purpose: Classify individual clauses as either harmful or beneficial for the consumer.'
    )
    pdf.bullet('Algorithm: Multinomial Naive Bayes (MultinomialNB)')
    pdf.bullet('TF-IDF features: N-grams 1-3, max 2000 features, English stop words removed')
    pdf.bullet('Training data: 90 samples (45 harmful, 45 beneficial), hardcoded')
    pdf.bullet('Train/test split: 80/20 stratified (72 train, 18 test)')
    pdf.bullet('Accuracy: 66.7% | Cross-validation mean: 73.3% (5-fold)')
    pdf.bullet('Precision: harmful=80.0%, beneficial=61.5%')
    pdf.bullet('Recall: harmful=44.4%, beneficial=88.9%')
    pdf.code_block(
        'Pipeline: TfidfVectorizer(ngram_range=(1,3), max_features=2000, stop_words="english")\n'
        '         -> MultinomialNB(alpha=0.1)'
    )

    pdf.sub_heading('Model 3: Risk Scorer')
    pdf.body_text(
        'Purpose: Predict a continuous risk score from 0 (safe) to 10 (highly risky) for the entire document.'
    )
    pdf.bullet('Algorithm: Random Forest Regressor (100 trees, max depth 10)')
    pdf.bullet('TF-IDF features: Unigrams + bigrams, max 1500 features, English stop words removed')
    pdf.bullet('Training data: 44 samples with risk scores (14 high-risk, 14 medium, 16 low)')
    pdf.bullet('Train/test split: 80/20 (35 train, 9 test)')
    pdf.bullet('RMSE: 2.35 | R-squared: 0.449')
    pdf.bullet('Output mapping: 0-3 = LOW (Safe to Sign), 4-6 = MEDIUM (Negotiate), 7-10 = HIGH (Consider Alternatives)')
    pdf.code_block(
        'Pipeline: TfidfVectorizer(ngram_range=(1,2), max_features=1500, stop_words="english")\n'
        '         -> RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)'
    )

    pdf.talking_point(
        'Presenter: "We trained three models. The Document Classifier achieves 92% accuracy in identifying '
        'document types. The Clause Classifier uses Naive Bayes with trigram features to flag harmful clauses. '
        'The Risk Scorer uses Random Forest regression to assign a 0-10 risk score. All models follow a '
        'TF-IDF vectorization pipeline and are persisted as joblib files for fast loading."'
    )

    # ===== 5. LLM INTEGRATION =====
    pdf.section_heading('LLM Integration (Groq / Llama 3.1)')

    pdf.sub_heading('Provider Chain')
    pdf.body_text(
        'The system uses Groq API (OpenAI-compatible) running Llama 3.1 8B Instant model. '
        'The integration is handled through the OpenAI Python SDK with a custom base URL.'
    )
    pdf.code_block(
        'LLM_PROVIDER=openai\n'
        'LLM_MODEL=llama-3.1-8b-instant\n'
        'LLM_BASE_URL=https://api.groq.com/openai/v1\n'
        'Timeout: 15 seconds | Temperature: 0.2'
    )

    pdf.sub_heading('Three Prompt Templates')
    pdf.bullet(
        'Document Analysis Prompt: Asks the LLM to analyze the full document and return a JSON object with '
        'risk score (0-10), rating (Good/Mixed/Bad), recommendation, summary, checklist, questions, and alternatives.'
        ' Input text truncated to 4,000 characters.'
    )
    pdf.bullet(
        'Clause Analysis Prompt: Asks the LLM to analyze each clause and return a JSON array with title, '
        'risk level, category, text, explanation, negotiation suggestion, confidence, page number, and section. '
        ' Input text truncated to 3,000 characters.'
    )
    pdf.bullet(
        'Chat/Negotiation Prompt: Provides RAG context + conversation history (last 5 messages) and asks the LLM '
        'to answer user questions in markdown format. Includes disclaimer to not provide legal advice.'
    )

    pdf.sub_heading('Fallback Architecture')
    pdf.body_text(
        'The system implements a multi-layer fallback chain to ensure robustness:'
    )
    pdf.bullet('Layer 1: Primary LLM call with 15-second timeout')
    pdf.bullet('Layer 2: Keyword heuristic fallback for risk scoring (counts harmful vs beneficial keywords)')
    pdf.bullet('Layer 3: ML-generated clauses from document chunks when LLM is unavailable')
    pdf.bullet('Layer 4: Hardcoded defaults if everything fails')

    pdf.talking_point(
        'Presenter: "We use Groq API running Llama 3.1 8B Instant. The system prompts the LLM three ways: '
        'full document analysis returning structured JSON, per-clause risk analysis returning a JSON array, '
        'and a chat interface for user Q&A. If the LLM is unavailable or times out, we fall back to our '
        'keyword heuristic for scoring and ML-generated clauses from document chunks."'
    )

    # ===== 6. RAG PIPELINE =====
    pdf.section_heading('RAG Pipeline (Retrieval-Augmented Generation)')
    pdf.body_text(
        'The RAG pipeline enables document-grounded question answering. When a user asks a question, the system '
        'retrieves relevant sections from the document using semantic similarity and feeds them to the LLM as context.'
    )

    pdf.sub_heading('Pipeline Steps')
    pdf.bullet('1. Document uploaded: PDF text is extracted page-by-page via PyMuPDF')
    pdf.bullet('2. Text is chunked: spaCy sentence-aware splitting into 1000-char chunks with 200-char overlap')
    pdf.bullet('3. Embeddings generated: each chunk is encoded to 384-dim vector via all-MiniLM-L6-v2')
    pdf.bullet('4. Stored in ChromaDB: chunks + embeddings persisted in a collection per document')
    pdf.bullet('5. User query: embedded with the same model and searched in ChromaDB (cosine similarity)')
    pdf.bullet('6. Top-5 chunks retrieved: most semantically relevant sections are returned')
    pdf.bullet('7. Context + query sent to LLM: the LLM generates a grounded response')

    pdf.sub_heading('ChromaDB Configuration')
    pdf.bullet('Backend: PersistentClient (data survives restarts)')
    pdf.bullet('Index: HNSW (Hierarchical Navigable Small World) with cosine distance')
    pdf.bullet('Collection naming: doc_{document_id} (sanitized, max 50 chars)')
    pdf.bullet('Thread safety: ThreadPoolExecutor (max 2 workers) for sync ChromaDB calls')

    pdf.sub_heading('Embedding Model')
    pdf.bullet('Model: all-MiniLM-L6-v2 from sentence-transformers (80MB)')
    pdf.bullet('Dimensions: 384 (efficient balance of speed and quality)')
    pdf.bullet('Cache: HuggingFace models cached in backend/model_cache/ to avoid re-downloads')

    pdf.talking_point(
        'Presenter: "For the RAG pipeline, we use all-MiniLM-L6-v2 to generate 384-dimensional embeddings '
        'of document chunks, stored in ChromaDB with an HNSW index for fast cosine similarity search. '
        'When a user asks a question, we embed the query, retrieve the top-5 most relevant chunks from '
        'ChromaDB, and feed them as context to the LLM for a grounded response."'
    )

    # ===== 7. DATABASE DESIGN =====
    pdf.section_heading('Database Design (MongoDB Atlas)')
    pdf.body_text(
        'The system uses MongoDB Atlas (cloud-hosted, cluster name: clausegaurd) as the primary data store. '
        'The database contains three collections managed via the Motor async driver.'
    )

    pdf.sub_heading('Collection: users')
    pdf.code_block(
        '{\n'
        '  _id: ObjectId,\n'
        '  user_id: "user_a1b2c3d4e5f6",\n'
        '  email: "user@example.com",\n'
        '  name: "John Doe",\n'
        '  password_hash: "$2b$12$...",  (bcrypt, for email auth)\n'
        '  picture: "https://...",        (Google profile, optional)\n'
        '  created_at: ISODate,\n'
        '  auth_provider: "email" | "google"\n'
        '}'
    )

    pdf.sub_heading('Collection: documents')
    pdf.code_block(
        '{\n'
        '  _id: ObjectId,\n'
        '  document_id: "doc_a1b2c3d4e5f6",\n'
        '  user_id: "user_...",\n'
        '  filename: "loan_agreement.pdf",\n'
        '  file_size: 245000,\n'
        '  content_hash: "sha256hex...",    (SHA-256 dedup)\n'
        '  page_count: 3,\n'
        '  extracted_text: "[Page 1]\\n...",\n'
        '  document_type: "loan" | "lease" | "credit_card" | "unknown",\n'
        '  status: "uploaded" | "processing" | "analyzed" | "error",\n'
        '  created_at: ISODate,\n'
        '  analyzed_at: ISODate | null\n'
        '}'
    )

    pdf.sub_heading('Collection: analyses')
    pdf.code_block(
        '{\n'
        '  _id: ObjectId,\n'
        '  analysis_id: "analysis_a1b2c3d4e5f6",\n'
        '  document_id: "doc_...",\n'
        '  overall_risk_score: 6.5,            (float 0-10)\n'
        '  overall_rating: "Good" | "Mixed" | "Bad",\n'
        '  recommendation: "Safe to Sign" | "Negotiate Terms" | "Walk Away...",\n'
        '  summary: "2-3 sentence analysis summary",\n'
        '  clauses: [{                           (array of clause objects)\n'
        '    clause_id, title, text, risk_level,\n'
        '    category, explanation,\n'
        '    negotiation_suggestion, confidence,\n'
        '    page_number, section\n'
        '  }],\n'
        '  checklist: [...],\n'
        '  questions_for_lender: [...],\n'
        '  alternatives_if_refused: [...],\n'
        '  created_at: ISODate\n'
        '}'
    )

    pdf.talking_point(
        'Presenter: "We chose MongoDB Atlas for its flexibility with JSON-like documents. The users collection '
        'stores authentication data with bcrypt-hashed passwords. The documents collection stores uploaded PDF '
        'metadata, extracted text, and processing status. The analyses collection is the most complex, storing '
        'the complete analysis result including all detected clauses, risk scores, recommendations, and '
        'negotiation suggestions."'
    )

    # ===== 8. ANALYSIS PIPELINE =====
    pdf.section_heading('Analysis Pipeline - Step by Step')
    pdf.body_text(
        'The core analysis pipeline is triggered when a user uploads a document and requests analysis. '
        'The entire process runs asynchronously and typically completes in under 30 seconds.'
    )

    pdf.sub_heading('Step 1: PDF Upload')
    pdf.bullet('File validated: PDF format, non-empty, under 50MB')
    pdf.bullet('Text extracted: page-by-page via PyMuPDF with layout preservation')
    pdf.bullet('Content hash: SHA-256 computed for deduplication')
    pdf.bullet('Document type classified: ML Document Type Classifier on first 5,000 characters')
    pdf.bullet('PDF saved to disk: uploads/{content_hash}.pdf')
    pdf.bullet('Document record created in MongoDB documents collection')
    pdf.bullet('RAG prepared: text chunked via spaCy, embedded with all-MiniLM-L6-v2, stored in ChromaDB')

    pdf.sub_heading('Step 2: ML Risk Scoring')
    pdf.bullet('First 10,000 chars of document text analyzed')
    pdf.bullet('Keyword heuristic: counts 37 harmful keywords (penalty, interest, arbitration, etc.) vs 20 beneficial keywords (grace period, fixed rate, disclosure, etc.)')
    pdf.bullet('Random Forest Risk Scorer predicts a 0-10 score from the same text')
    pdf.bullet('If ML score is in the uncertain range (5.5-6.5) and keyword count > 3, the heuristic score overrides')
    pdf.bullet('Final score clamped to 0-10 and mapped to LOW/MEDIUM/HIGH risk level')

    pdf.sub_heading('Step 3: LLM Document Analysis')
    pdf.bullet('First 4,000 characters of text sent to Groq (Llama 3.1) with analysis prompt')
    pdf.bullet('LLM returns JSON: risk_score, rating, recommendation, summary, checklist, questions, alternatives')
    pdf.bullet('15-second timeout; if exceeded, LLM considered unavailable')

    pdf.sub_heading('Step 4: LLM Clause Analysis')
    pdf.bullet('First 3,000 characters sent for clause-level analysis')
    pdf.bullet('LLM returns JSON array of clause objects with risk levels and negotiation suggestions')
    pdf.bullet('Each clause enriched with ML classifier prediction (Naive Bayes) for comparison')

    pdf.sub_heading('Step 5: Merge Results')
    pdf.bullet('If LLM succeeded: blend LLM score with heuristic/ML score (override if LLM returns generic 5-7)')
    pdf.bullet('If LLM failed: use heuristic score + ML-generated clauses from document chunks')
    pdf.bullet('Score mapped to rating: 0-3=Good/Safe, 4-6=Mixed/Negotiate, 7-10=Bad/Walk Away')
    pdf.bullet('Analysis saved to MongoDB analyses collection')
    pdf.bullet('Document status updated to "analyzed"')
    pdf.bullet('Full result returned to frontend')

    pdf.talking_point(
        'Presenter: "The analysis pipeline runs in five steps. First, the PDF is uploaded and text is extracted. '
        'Second, our ML Random Forest model predicts a risk score, supplemented by a keyword heuristic. Third, '
        'the LLM analyzes the document and returns structured JSON. Fourth, the LLM analyzes individual clauses. '
        'Finally, we merge ML and LLM results - if the LLM gives a generic mid-range score, we prefer our '
        'keyword heuristic for more varied and meaningful scores."'
    )

    # ===== 9. AUTHENTICATION =====
    pdf.section_heading('Authentication System')
    pdf.body_text(
        'The system supports two authentication methods: email/password registration and Google OAuth. '
        'Authentication is managed via JWT tokens stored in httpOnly cookies for XSS protection.'
    )

    pdf.sub_heading('Key Features')
    pdf.bullet('Email/Password: Registration with bcrypt password hashing and JWT token generation')
    pdf.bullet('Google OAuth: Session exchange via configured OAuth endpoint; upsert for Google accounts')
    pdf.bullet('Cookie-based sessions: JWT stored in httpOnly cookie (session_token), not accessible to JavaScript')
    pdf.bullet('Bearer token fallback: Authorization header accepted alongside cookies')
    pdf.bullet('Rate limiting: 5 req/min for register, 10 req/min for login (via slowapi)')
    pdf.bullet('Session validation: Verified on every page load via GET /api/auth/me')
    pdf.bullet('Token expiry: 7 days (configurable via JWT_EXPIRE_HOURS)')
    pdf.bullet('Password security: bcrypt with gensalt() for password hashing')

    pdf.talking_point(
        'Presenter: "For authentication, we support both email/password and Google OAuth. Security was a key '
        'concern - passwords are hashed with bcrypt, and JWT tokens are stored in httpOnly cookies, making '
        'them inaccessible to JavaScript and immune to XSS attacks. Rate limiting prevents brute force attacks '
        'on the login endpoint."'
    )

    # ===== 10. FRONTEND COMPONENTS =====
    pdf.section_heading('Frontend UI Components')
    pdf.body_text(
        'The frontend provides a comprehensive user interface with seven main pages and multiple reusable components.'
    )

    pdf.sub_heading('Pages')
    pdf.bullet('Home: Landing page with hero section, feature cards, and step-by-step workflow')
    pdf.bullet('Upload: Drag-and-drop PDF upload with progress tracking')
    pdf.bullet('Analysis: Side-by-side layout with PDF viewer (left) and analysis dashboard (right)')
    pdf.bullet('Dashboard: Document management with search, sort, and delete')
    pdf.bullet('ML Dashboard: View model metrics, retrain models, see technical details')
    pdf.bullet('Login / Register: Email/password forms with Google OAuth option')

    pdf.sub_heading('Key Components')
    pdf.bullet('RiskScoreGauge: Semi-circular gauge chart (recharts PieChart) showing 0-10 risk score with green/amber/red coloring')
    pdf.bullet('PDFViewer: Page-by-page PDF rendering with zoom, navigation, and search')
    pdf.bullet('ClauseRiskCard: Individual clause display with risk badge, text, explanation, and negotiation suggestion')
    pdf.bullet('ClauseSummaryTable: Sortable and filterable table of all clauses with risk level filtering')
    pdf.bullet('ChatInterface: Document Q&A with markdown rendering and conversation history')
    pdf.bullet('AnalysisDashboard: Tabbed interface (Clauses, Summary Table, Chat, Checklist)')
    pdf.bullet('40+ shadcn/ui primitives: Button, Card, Dialog, Tabs, Table, Badge, etc.')

    pdf.sub_heading('State Management (Zustand)')
    pdf.bullet('useAnalysisStore: Current document, analysis results, analysis progress, documents list, chat messages')
    pdf.bullet('useThemeStore: Light/dark theme toggle, persisted to localStorage')
    pdf.bullet('useAuthStore: User profile, authentication status, persisted to localStorage')
    pdf.bullet('All API calls use Axios with withCredentials: true for cookie-based auth')

    pdf.talking_point(
        'Presenter: "The frontend has seven pages built with React and Tailwind CSS. The analysis page is the '
        'most complex, with a side-by-side layout showing the PDF on the left and analysis tabs on the right - '
        'clause cards, a sortable table, a chat interface, and a checklist. All state is managed with Zustand stores."'
    )

    # ===== 11. API ENDPOINTS =====
    pdf.section_heading('API Endpoints')
    pdf.body_text('The FastAPI backend exposes the following RESTful endpoints:')

    pdf.sub_heading('Authentication (prefix: /api/auth)')
    pdf.bullet('POST /register - Register with email/password')
    pdf.bullet('POST /login - Login with email/password')
    pdf.bullet('POST /session - Google OAuth session exchange')
    pdf.bullet('GET /me - Get current user profile (session validation)')
    pdf.bullet('POST /logout - Clear session cookie')

    pdf.sub_heading('Upload (prefix: /api/upload)')
    pdf.bullet('POST /upload - Upload PDF (multipart, max 50MB)')
    pdf.bullet('GET /{document_id}/file - Download original PDF')

    pdf.sub_heading('Analysis (prefix: /api/analyze)')
    pdf.bullet('POST /analyze - Run full analysis pipeline')
    pdf.bullet('GET /{document_id} - Get cached analysis')
    pdf.bullet('GET /documents/list - List user documents')
    pdf.bullet('DELETE /{document_id} - Delete document + analysis + vectors')

    pdf.sub_heading('Chat (prefix: /api/chat)')
    pdf.bullet('POST /chat - Ask question about document (RAG + LLM)')
    pdf.bullet('GET /search - Semantic search within document')

    pdf.sub_heading('ML (prefix: /api/ml)')
    pdf.bullet('POST /train - Retrain all 3 ML models')
    pdf.bullet('GET /metrics - Get training metrics')
    pdf.bullet('POST /classify/clause - Classify single clause')
    pdf.bullet('POST /risk-score - Score document risk')
    pdf.bullet('POST /classify/document-type - Classify document type')

    pdf.sub_heading('Health')
    pdf.bullet('GET / - API info root')
    pdf.bullet('GET /api/health - Health check')

    # ===== 12. MODEL PERFORMANCE =====
    pdf.section_heading('Model Performance & Evaluation')
    pdf.body_text('All three models were evaluated using train/test splits with stratified sampling to maintain class balance.')

    pdf.sub_heading('Document Type Classifier (SVM)')
    pdf.code_block(
        'Accuracy:  91.7%   (48 train / 12 test)\n'
        'CV Mean:   95.0%   (3-fold cross-validation)\n'
        '                    precision  recall  f1-score\n'
        '  credit_card        1.00      1.00     1.00\n'
        '  lease              0.80      1.00     0.89\n'
        '  loan               1.00      0.75     0.86'
    )

    pdf.sub_heading('Clause Classifier (Naive Bayes)')
    pdf.code_block(
        'Accuracy:  66.7%   (72 train / 18 test)\n'
        'CV Mean:   73.3%   (5-fold cross-validation)\n'
        '                    precision  recall  f1-score\n'
        '  harmful            0.80      0.44     0.57\n'
        '  beneficial         0.62      0.89     0.73'
    )

    pdf.sub_heading('Risk Scorer (Random Forest)')
    pdf.code_block(
        'MSE:   5.50     (Mean Squared Error)\n'
        'RMSE:  2.35     (Root Mean Squared Error on 0-10 scale)\n'
        'R2:    0.449    (Coefficient of Determination)\n'
        'Train: 35 samples | Test: 9 samples'
    )

    pdf.note_box(
        'NOTE: The Clause Classifier shows low recall for harmful (44.4%) - it misses many harmful clauses '
        'but when it flags one as harmful, it is correct 80% of the time. The Risk Scorer has moderate '
        'predictive power (R2=0.449) due to the small training dataset of only 44 samples.'
    )

    pdf.talking_point(
        'Presenter: "The Document Type Classifier performs well at 92% accuracy. The Clause Classifier achieves 67% '
        'accuracy with 80% precision for harmful clauses. The Risk Scorer has an RMSE of 2.35 on a 0-10 scale, '
        'which is reasonable given only 44 training samples. All models are limited by small training datasets '
        'and would benefit significantly from more labeled data."'
    )

    # ===== 13. CODE STRUCTURE =====
    pdf.section_heading('Project Code Structure')
    pdf.body_text('The project is organized into three main directories with a clear separation of concerns.')

    pdf.sub_heading('Backend Directory (40 Python files)')
    pdf.code_block(
        'backend/\n'
        '  server.py                   FastAPI entry point (Uvicorn)\n'
        '  core/                       Config, security, rate limiter\n'
        '    config.py                  Constants from .env\n'
        '    security.py                JWT, bcrypt, auth helpers\n'
        '    limiter.py                 slowapi rate limiter\n'
        '  api/                        FastAPI routers\n'
        '    endpoints/\n'
        '      auth.py                  Authentication endpoints\n'
        '      upload.py                File upload endpoints\n'
        '      analyze.py               Analysis pipeline endpoint\n'
        '      chat.py                  RAG chat endpoint\n'
        '      ml.py                    ML training and inference\n'
        '    deps.py                    Dependency injection\n'
        '  models/                     Pydantic + DB CRUD\n'
        '    user.py, document.py, analysis.py\n'
        '  services/                   Business logic layer\n'
        '    llm_service.py            LLM orchestration + parsers\n'
        '    rag_service.py            RAG context builder\n'
        '    vector_store.py           ChromaDB operations\n'
        '    chunking_service.py       spaCy text chunking\n'
        '    embedding_service.py      all-MiniLM-L6-v2\n'
        '    pdf_service.py            PyMuPDF extraction\n'
        '  integrations/llm/\n'
        '    chat.py                   LlmChat (OpenAI/Groq/Ollama)\n'
        '  prompts/                    System prompts\n'
        '    analysis_prompt.py        Document analysis\n'
        '    clause_risk_prompt.py     Clause analysis\n'
        '    negotiation_prompt.py     Chat/negotiation\n'
        '  ml/                         Model implementations\n'
        '    risk_scorer.py            Random Forest\n'
        '    clause_classifier.py      Naive Bayes\n'
        '    document_classifier.py    SVM\n'
        '    model_trainer.py          Training orchestrator'
    )

    pdf.sub_heading('Frontend Directory')
    pdf.code_block(
        'frontend/\n'
        '  src/\n'
        '    App.js                    Main app (routing, nav, auth)\n'
        '    pages/                    7 page components\n'
        '    components/               8 reusable components\n'
        '      ui/                     40+ shadcn/ui primitives\n'
        '    hooks/                    Custom React hooks\n'
        '    services/api.js           Axios API client\n'
        '    store/                    Zustand state stores\n'
        '    lib/utils.js              cn() utility\n'
        '  .env                        REACT_APP_BACKEND_URL'
    )

    # ===== 14. LIMITATIONS =====
    pdf.section_heading('Limitations & Future Work')

    pdf.sub_heading('Current Limitations')
    pdf.bullet('Limited Training Data: All models trained on small datasets (44-90 samples), limiting generalization')
    pdf.bullet('English Only: No support for multilingual documents')
    pdf.bullet('No OCR: Requires selectable PDF text; scanned documents not supported')
    pdf.bullet('Clause Classifier: Low recall for harmful (44%) - misses many harmful clauses')
    pdf.bullet('Risk Scorer: Moderate R2 (0.45) - needs more training data for reliable scoring')
    pdf.bullet('LLM Token Limits: Free Groq tier has 6,000 TPM limit; full document analysis requires truncation')
    pdf.bullet('No Streaming: Analysis returns full response; no token-by-token streaming')

    pdf.sub_heading('Future Improvements')
    pdf.bullet('Expand Training Data: Collect more labeled finance agreements to improve all model metrics')
    pdf.bullet('Domain-Specific Models: Fine-tune LegalBERT or FinBERT for better clause understanding')
    pdf.bullet('Add OCR: Support scanned document images via Tesseract or cloud OCR')
    pdf.bullet('Multi-language Support: Extend analysis to other languages')
    pdf.bullet('Active Learning: Allow users to correct classifications, improving models over time')
    pdf.bullet('Streaming UI: Implement SSE/WebSocket for real-time token streaming')
    pdf.bullet('PDF Report Export: Generate downloadable PDF reports with analysis results')
    pdf.bullet('Enhanced Caching: Cache LLM responses for similar document types')

    pdf.talking_point(
        'Presenter: "The main limitation is our small training data - 90 samples for the clause classifier, '
        '44 for the risk scorer. This limits generalization. The clause classifier has low recall for harmful '
        'clauses at 44%. Future work includes collecting more labeled data, fine-tuning domain-specific models '
        'like LegalBERT, adding OCR for scanned documents, and implementing token streaming for the UI."'
    )

    # ===== 15. CONCLUSION =====
    pdf.section_heading('Conclusion')
    pdf.body_text(
        'ClauseGuard successfully demonstrates the application of machine learning and NLP techniques to '
        'finance agreement analysis. The system combines traditional ML classifiers (SVM, Naive Bayes, Random Forest) '
        'for structured classification tasks with modern RAG architecture for open-ended question answering '
        'via a Large Language Model.'
    )

    pdf.sub_heading('Key Achievements')
    pdf.bullet('End-to-end pipeline: PDF upload to actionable recommendations in under 30 seconds')
    pdf.bullet('Three specialized ML models: document type classifier (92% accuracy), clause classifier (67%), risk scorer (RMSE 2.35)')
    pdf.bullet('RAG-based chat: Document-grounded Q&A using ChromaDB vector search + LLM')
    pdf.bullet('Production-grade: FastAPI async backend, React frontend, MongoDB Atlas, cookie-based auth')
    pdf.bullet('Fallback robustness: Multi-layer fallback ensures the system works even when the LLM is unavailable')
    pdf.bullet('User-friendly UI: Side-by-side analysis view, risk gauge visualization, clause cards with negotiation tips')

    pdf.sub_heading('Final Remarks')
    pdf.body_text(
        'While model accuracy is constrained by training data size, the architecture provides a solid foundation '
        'for a production system with expanded datasets. The dual ML + LLM approach offers the best of both worlds: '
        'fast, deterministic ML classification for structured tasks and flexible, context-aware LLM analysis for '
        'nuanced document understanding. The keyword heuristic fallback ensures meaningful risk scores even when '
        'models are uncertain.'
    )

    pdf.talking_point(
        'Presenter: "To conclude, ClauseGuard provides a complete, working solution for finance agreement analysis. '
        'It combines the speed of traditional ML with the flexibility of modern LLMs, all wrapped in a production-grade '
        'web application. The architecture is modular, extensible, and designed to improve as more training data becomes '
        'available. Thank you for your attention. I am happy to answer any questions."'
    )

    # Save the PDF
    output_path = 'ClauseGuard_Presentation_Script.pdf'
    pdf.output(output_path)
    print(f'PDF generated: {output_path}')
    return output_path


if __name__ == '__main__':
    build_pdf()
