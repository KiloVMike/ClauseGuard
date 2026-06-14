# plan.md (Updated)

## 1) Objectives
- Deliver a complete, production-grade **RAG-based Finance Agreement Analyzer** (React + FastAPI) that supports **PDF upload**, **clause extraction**, **clause-level risk analysis**, and **document-grounded chat**.
- Ensure this is a credible **academic ML project** with reproducible **training + evaluation** for:
  - Clause harmful/beneficial classification
  - Document type classification (loan/lease/credit card)
  - Document-level risk scoring (0–10)
- Use **ChromaDB (persistent)** as the vector database for semantic retrieval.
- Use **sentence-transformers embeddings** with a storage-safe cache strategy (**HF cache moved off `/root`**). Final implementation uses **all-MiniLM-L6-v2** embeddings (384-dim) due to environment constraints encountered during model downloads.
- Use **OpenAI GPT-4.1** (via LLM API key) for:
  - Document-level analysis
  - Clause-by-clause detailed risk explanations
  - Negotiation suggestions
  - RAG-based chat grounded in retrieved document chunks
- Provide **authentication** supporting both:
  - **Email/password + JWT via httpOnly cookie session** (no JS-accessible token storage)
  - **Google OAuth** (session exchange sets cookie)
- Address code review security, reliability, and maintainability issues:
  - Replace **MD5 → SHA-256** for file checksums
  - Remove/avoid dangerous execution patterns (e.g., `eval`) in codebase
  - Ensure global singletons are safely initialized and typed
  - Fix React hook dependency issues to prevent stale closures
  - Use stable keys in lists to avoid UI reconciliation bugs
  - **Remove access-token persistence in localStorage** and rely solely on **httpOnly cookies** (XSS mitigation)
  - **Refactor high-complexity backend and frontend components** to reduce cyclomatic complexity and improve maintainability
- Deliver complete documentation:
  - `README.md` (run instructions, env vars, API overview)
  - `PROJECT_REPORT.md` (academic write-up with methodology, pipeline, metrics, limitations)

---

## 2) Implementation Steps (Phased)

### Phase 1 — Core Workflow POC (isolation; validate hardest path first)
**Goal:** Prove the end-to-end pipeline works: **PDF → extract → chunk → embed → Chroma persist → retrieve → GPT-4 analysis**.

**What was validated (Completed):**
- Multi-page PDF extraction using **PyMuPDF**
- Sentence-aware chunking using **SpaCy**
- Embedding generation using **sentence-transformers**
- **ChromaDB persistence** verified across restarts
- Retrieval relevance tested with multiple queries
- LLM analysis tested using **LLM API key + OpenAI GPT-4.1**

**Important implementation update (Completed):**
- The plan originally specified **BGE-base-v1.5 (768-dim)**.
- During POC, model downloads failed due to cache space limitations on `/root`.
- Resolution: enforce HF cache to `/app/backend/model_cache`, and use **all-MiniLM-L6-v2 (384-dim)** for embeddings in the deployed app.

**Exit criteria (Met):**
- Deterministic chunking, persistent vector store, reliable retrieval, successful LLM analysis.

---

### Phase 2 — V1 App Development (MVP around proven core)
**Goal:** Build the complete end-user workflow and UX.

**Completed implementation:**
- **Backend (FastAPI + MongoDB)**
  - Upload API: stores PDF and extracted text, computes checksum, persists metadata
  - Analysis API: ML risk scoring + LLM document analysis + LLM clause analysis + ML clause classification merge
  - Chat API: RAG retrieval (top-k) + GPT-4.1 response grounded in document context
  - Vector store: **ChromaDB persistent collections per document**
- **Frontend (React + Tailwind + shadcn/ui)**
  - Home, Upload, Analysis (side-by-side), Dashboard
  - Responsive layout (mobile uses tabs, desktop uses resizable panels)
  - Risk score gauge, clause cards, sortable/filterable summary table
  - Document chat interface with markdown rendering
  - Dark/light theme toggle persisted via Zustand

**Testing checkpoint (Met):**
- End-to-end verification performed using the testing agent:
  - Health check
  - Upload
  - Analyze
  - Chat
  - UI navigation + theme toggle
- Fix applied: `react-pdf` CSS import path issue (PDF viewer now loads reliably)

---

### Phase 3 — ML Training + Evaluation (academic requirements)
**Goal:** Provide train/test and reproducible model artifacts + metrics.

**Completed implementation:**
- Implemented **3 scikit-learn models** with persistence:
  1. **Clause Classifier**: TF-IDF + Multinomial Naive Bayes
  2. **Document Type Classifier**: TF-IDF + Linear SVM
  3. **Risk Scorer**: TF-IDF + Random Forest Regressor
- Implemented a **training orchestration** module:
  - Train/test split
  - Cross-validation (where applicable)
  - Metrics persisted to `ml_models/training_metrics.json`
- Added **ML API endpoints**:
  - `POST /api/ml/train`
  - `GET /api/ml/metrics`
  - Classification and scoring endpoints
- Added **Frontend ML Dashboard** (`/ml`):
  - Displays model status and training metrics
  - Supports retraining from the UI

**Code review hardening applied (Completed):**
- Replaced unsafe **pickle** persistence with **joblib** for model artifacts and **JSON** for metrics.

**Testing checkpoint (Met):**
- Model train/load/predict functionality validated in runtime initialization and API calls.

---

### Phase 4 — Authentication + Hardening (Email/JWT + Google OAuth)
**Goal:** Add authentication without breaking core features; enable user isolation; remove JS-accessible token storage.

**Completed implementation:**
- Backend:
  - Email/password registration and login with bcrypt hashing
  - JWT creation/verification
  - **httpOnly cookie session** (`session_token`) set on **register**, **login**, and **OAuth session exchange**
  - Google OAuth session exchange via configured OAuth session endpoint
  - MongoDB user storage with upsert for Google accounts
  - Logout clears cookie
- Frontend:
  - Login and registration pages
  - Google OAuth initiation and callback processing via `session_id`
  - API client uses `withCredentials: true` and relies on cookie session
  - Removed `access_token` storage and reads from **localStorage**
  - Added lightweight auth-loss handling on 401 (event-based) to clear local user state
  - Navbar user avatar/menu with logout

**Security note (Resolved):**
- Prior state: token stored in `localStorage` + also set in cookie.
- Current state: **cookie-only auth** (token not accessible to JavaScript) to mitigate XSS token theft.

**Testing checkpoint (Met):**
- Backend cookie-auth tests pass (register/login/me/logout; post-logout `/me` returns 401)
- Frontend flows verified (register → dashboard, upload → analysis, logout, login)

---

### Phase 5 — Production Polish + Docs/Report
**Goal:** Stabilize UX, apply code review fixes, and deliver reproducible documentation.

**Completed deliverables:**
- `README.md`
  - Setup instructions, env vars, API overview, architecture notes
- `PROJECT_REPORT.md`
  - Academic report including background, methodology, pipeline, metrics, limitations, and references

**Code review fixes applied (Completed):**
- **Security**: MD5 → **SHA-256** for file checksums
- **Reliability**: global singletons (`_client`, `_db`, `_model`, `_classifier`, `_scorer`) safely typed/initialized
- **Frontend correctness**: fixed hook dependency arrays and stale closures
- **UI stability**: replaced array-index keys with more stable unique keys in lists
- **Debuggability**: removed empty catch blocks; added logging
- **Maintainability (newly completed):**
  - Refactored high-complexity backend modules:
    - `services/chunking_service.py`
    - `services/llm_service.py`
    - `api/endpoints/analyze.py`
    - `api/endpoints/upload.py`
  - Refactored high-complexity frontend modules:
    - `pages/AnalysisPage.jsx` (hook + sub-components)
    - `components/ClauseSummaryTable.jsx` (sub-components + helper fns)
    - `App.js` Navigation (sub-components; clearer structure)

**Testing checkpoint (Met):**
- Testing agent results after all refactors/hardening:
  - Backend: **100% (12/12)** tests passed
  - Frontend: **95%** (core flows validated; minor timing limitations in automated UI session)

**Notes / Remaining optional enhancements (Post-completion backlog):**
- Implement export-to-PDF report generation from the analysis page (UI includes button; full report rendering can be enhanced)
- Add OCR support for scanned PDFs
- Expand labeled datasets for clause/risk models and rerun training to improve evaluation
- Add streaming token-by-token UI for LLM responses (analysis currently returns full responses)
- Consider tightening cookie settings for local/dev environments (e.g., `secure`/`samesite`) behind env flags if needed

---

## 3) Next Actions
(All core phases are complete; remaining items are optional enhancements.)
1. **Optional**: Implement/export a full downloadable PDF report including risk gauge + clause table + recommendations.
2. **Optional**: Add OCR (Tesseract or cloud OCR) for scanned PDFs.
3. **Optional**: Expand labeled datasets for clause/risk models and rerun training to improve evaluation.
4. **Optional**: Add streaming UI for LLM responses (SSE/WebSocket token streaming).
5. **Optional**: Add more robust frontend E2E coverage for the analysis page UI (Playwright timing/fixtures).

---

## 4) Success Criteria
**Met (Core):**
- End-to-end flow works: upload PDF → analyze → clause-level outputs → RAG chat grounded in retrieved chunks.
- ChromaDB persistence verified across restarts.
- ML pipeline includes train/test + persisted models + metrics visible in `/ml` dashboard.
- Auth supports email/JWT and Google OAuth.
- Documentation completed (`README.md`, `PROJECT_REPORT.md`).

**Met (Code review / hardening):**
- Pickle deserialization replaced with **joblib + JSON** persistence.
- **SHA-256** used for file checksums.
- Global singleton initialization issues addressed with type hints and defaults.
- React hook dependency issues mitigated (useCallback/useEffect dependencies corrected; refs used where needed).
- Array index keys removed where flagged.
- Empty catch blocks replaced with logging.
- **JWT token removed from localStorage; cookie-only session auth implemented end-to-end.**
- **High-complexity backend/frontend code refactored and verified via tests.**

**Adjusted from original plan:**
- Embeddings are **all-MiniLM-L6-v2 (384-dim)** rather than BGE-base-v1.5 (768-dim) due to environment cache constraints discovered during POC; cache path is explicitly set to ensure reliable deployments.
