# MindScan AI — Social Media Depression Detection & MoodFeed™

**MindScan AI** is a lightweight, interpretable multimodal framework for detecting depression signals from social media posts (text and images) and delivering automated therapeutic reverse-feed interventions via **MoodFeed™**.

> **Clinical Disclaimer:** MindScan AI is strictly a research and assistive screening tool, not a medical diagnostic device. It does not replace evaluation by a licensed mental health professional.

---

## Key Features

- **Multimodal Screening (`/`)**: Analyzes text posts, images, or both using 70% text / 30% visual late fusion.
- **Negation-Preserving NLP & Crisis Safety Net**: Expands contractions while preserving negations (`not`, `never`, `cannot`) and pairs supervised ML with a tiered heuristic override for crisis/self-harm phrases and masked distress.
- **5-Tier Severity Continuum & 6-Emotion Breakdown**: Maps risk scores (`0.00–1.00`) to `Minimal Risk`, `Low Risk`, `Moderate Risk`, `High Risk`, and `Severe Risk`, alongside keyword intensity scores for `Sadness`, `Anxiety`, `Hopelessness`, `Loneliness`, `Anger`, and `Numbness`.
- **MoodFeed™ Reverse-Feed Engine (`/users`, `/feed`, `/feed/simulate`)**: Tracks users across multiple posts, clusters them by moving-average severity into 5 intervention groups (`Crisis Support`, `Mood Boost`, `Uplift Feed`, `Balanced Feed`, `Positive Continue`), suppresses triggering content, and previews personalized therapeutic feeds in a mobile simulator.
- **Batch CSV Screening (`/batch`)**: Screens bulk CSV uploads (`text`, `tweet`, `post`, `statement`, `content`, etc.), persists results, and exports predictions as CSV.
- **Analytics Dashboard & History (`/dashboard`, `/history`)**: Displays screening KPIs, severity distributions, 30-day trends, and searchable/filterable SQLite prediction logs.
- **Automated Model Tournament & Evaluation (`/evaluation`)**: Compares 4 text classifiers and 2 visual classifiers, automatically selecting and persisting the highest-F1 models.
- **Calm Clinical Wellness UI**: Responsive web interface with a Serene Teal & Alabaster light theme and a Deep Slate-Teal dark theme toggle.

---

## Project Structure

```text
Social-Media-Depression-Detection/
├── app.py                        # Flask backend (page routes, REST APIs, background training)
├── model.py                      # Text preprocessing, 4-model NLP tournament, heuristic guard, fusion
├── utils.py                      # Contraction expansion & 40-dim visual feature extraction + scoring
├── database.py                   # SQLite persistence layer (predictions, users, user_posts)
├── train_image_model.py          # Visual affect classifier trainer (Gradient Boosting vs SVM-RBF)
├── download_dataset_images.py    # Optional DuckDuckGo dataset builder for dataset_images/
├── requirements.txt              # Python dependencies
├── run.bat                       # Windows launcher (auto-detects .venv/venv and opens browser)
├── mindscan.db                   # SQLite database (auto-initialized on startup)
├── models/                       # Saved trained models & evaluation metadata (git-ignored)
│   ├── model.pkl                 # Best serialized text classifier
│   ├── vectorizer.pkl            # Fitted TF-IDF vectorizer (unigrams + bigrams)
│   └── model_comparison.json     # Benchmark metrics & confusion matrices
├── templates/                    # Jinja2 HTML templates
│   ├── base.html                 # Shared layout, navbar, light/dark theme switcher
│   ├── index.html                # Multimodal analysis & model training UI
│   ├── dashboard.html            # KPI cards, severity chart, 30-day trend chart
│   ├── batch.html                # Bulk CSV prediction & export
│   ├── history.html              # Filterable prediction history
│   ├── users.html                # User profiles & post-level tracking
│   ├── feed.html                 # MoodFeed™ cluster breakdown
│   ├── feed_simulate.html        # Mobile MoodFeed™ card simulator
│   └── evaluation.html           # Model comparison & confusion matrix tables
├── static/
│   └── css/
│       └── style.css             # Theme variables (Calm Wellness Light & Dark) + UI styles
├── uploads/                      # Local CSV datasets & uploaded images (git-ignored)
├── paper_assets/                 # Architecture diagram & evaluation plots
├── MindScan_AI_IEEE_Paper.*      # IEEE paper (HTML, DOCX, PDF) & generators
├── test_predictions.py           # End-to-end text prediction test suite (10 cases)
├── test_heuristic.py             # Live /predict endpoint heuristic & crisis test script
└── test_image_model.py           # Visual pipeline smoke test on dataset_images/
```

---

## Models & Machine Learning Pipeline

### 1. Text Classification Pipeline (`model.py`, `utils.py`)
1. **Preprocessing (`preprocess_text`)**: Lowercases text, normalizes typographic quotes, expands English contractions (`can't` → `cannot`, `i'm` → `i am`, etc.), strips punctuation, and preserves negation words (`not`, `never`, `cannot`, `no`).
2. **Vectorization**: Sublinear `TfidfVectorizer` with `max_features=10,000`, `ngram_range=(1, 2)`, and `min_df=2`.
3. **4-Model Tournament (`train_model`)**: Evaluates 4 candidates on an 80/20 stratified train/test split (capped at 40,000 rows) and saves the highest-F1 classifier to `models/model.pkl`:
   - **Logistic Regression** (`solver='saga'`, `class_weight='balanced'`, `C=1.0`, `max_iter=300`)
   - **Naive Bayes** (`MultinomialNB(alpha=0.1)` wrapped in `CalibratedClassifierCV(cv=2)`)
   - **Linear SVM** (`LinearSVC(class_weight='balanced')` wrapped in `CalibratedClassifierCV(cv=2)`)
   - **SGD Classifier** (`loss='modified_huber'`, `class_weight='balanced'`, `max_iter=100`)

#### Current Saved Text Model Benchmark (`uploads/Combined_Data.csv`, 40,000 samples: 27,544 depressed / 12,456 normal)

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Linear SVM (Best)** | **95.14%** | **96.58%** | **96.35%** | **96.47%** |
| SGD Classifier | 93.99% | 97.81% | 93.36% | 95.53% |
| Logistic Regression | 93.39% | 97.59% | 92.68% | 95.07% |
| Naive Bayes | 91.06% | 92.11% | 95.17% | 93.62% |

4. **Heuristic Safety Guard (`_heuristic_score`)**:
   - **Tier 1 (Crisis Phrases)**: Explicit self-harm or suicidal ideation phrases return `0.97`.
   - **Tier 2 (Hard Depressive Signals)**: Persistent distress, anhedonia, sleep disruption, and masked sadness (`"pretending to be okay"`) return `0.90`.
   - **Tier 3 (Positive Override & Negation-Aware Word Delta)**: Checks strong recovery phrases (`0.10`) and negation-aware positive/negative word counts.
   - When a heuristic signal triggers (`h_score >= 0`), the text score blends **80% heuristic + 20% ML probability**; otherwise, it uses **100% ML probability**.

---

### 2. Visual Affect Pipeline (`utils.py`, `train_image_model.py`)
Images are resized to `128 × 128` RGB (`LANCZOS`) and converted into a **40-dimensional handcrafted feature vector** (`extract_image_features`) normalized to `[0, 1]`:

1. **Brightness & Luminance (5)**: Mean, median, standard deviation, ITU-R BT.601 luminance (`0.299R + 0.587G + 0.114B`), dark pixel ratio (`< 80`).
2. **Color Psychology (8)**: Vectorized mean HSV saturation, low-saturation ratio (`S < 0.15`), warm score (`R - B`), red ratio, blue ratio, monochromatic grey ratio, cold index, muted pixel ratio.
3. **Contrast & Dynamics (5)**: Per-channel `R/G/B` standard deviations, average contrast, 95th–5th percentile dynamic range.
4. **Texture & Sharpness (5)**: 2D Laplacian variance (sharpness), edge density, texture mean/std, texture uniformity.
5. **Spatial Composition (7)**: Center vs. corner brightness, left–right bilateral symmetry, upper/lower brightness, peripheral dark-corner (vignette) ratio.
6. **Histogram & Entropy (5)**: 8-bin grayscale dark/light pixel mass, Shannon entropy, intensity skewness, bimodality.
7. **Channel Imbalance (5)**: `|R - G|`, `|R - B|`, `|G - B|`, sepia tendency (`R > G > B`), cyan dominance.

- **Visual Training (`train_image_model.py`)**: Scales features with `StandardScaler` and compares **Gradient Boosting** (`n_estimators=200`, `max_depth=3`, `learning_rate=0.08`) against calibrated **SVM (RBF kernel, `C=10`)**, saving `models/image_gb_model.pkl`, `models/image_scaler.pkl`, and `models/image_model_meta.json`.
- **Fallback & Blending (`process_image`)**: When no visual ML model is trained, it uses the 9-factor `_heuristic_image_score`. When trained, it blends ML and heuristic scores weighted by training reliability (`min(reliability, 0.85)`).

---

### 3. Multimodal Late Fusion & MoodFeed™ Grouping

- **Late Fusion (`predict_depression`)**:
  - Text + Image: `0.70 × text_score + 0.30 × image_score`
  - Single Modality: `text_score` or `image_score` directly
  - Binary threshold: `> 0.50` → `Depressed`, otherwise `Not Depressed`
- **Severity Mapping (`get_severity_level`)**:
  - `< 0.20`: **Minimal Risk** → Group 4 (*Positive Continue*)
  - `0.20 – 0.39`: **Low Risk** → Group 3 (*Balanced Feed*)
  - `0.40 – 0.59`: **Moderate Risk** → Group 2 (*Uplift Feed*)
  - `0.60 – 0.79`: **High Risk** → Group 1 (*Mood Boost*)
  - `≥ 0.80`: **Severe Risk** → Group 0 (*Crisis Support*)

---

## Database Schema (`database.py` → `mindscan.db`)

- `predictions`: Stores single and batch screening records (`text_snippet`, `full_text`, `prediction`, `confidence`, `severity`, `emotions`, `text_score`, `image_score`, `has_image`, `timestamp`).
- `users`: Social media user profiles (`name`, `handle`, `platform`, `avatar_color`, `created_at`).
- `user_posts`: Posts analyzed per user (`user_id`, `text`, `prediction`, `confidence`, `severity`, `severity_score`, `emotions`, `timestamp`), used to compute each user's average MoodFeed™ group.

---

## API Routes (`app.py`)

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/`, `/dashboard`, `/batch`, `/history`, `/users`, `/feed`, `/feed/simulate`, `/evaluation` | Render web UI pages |
| `POST` | `/predict` | Multimodal prediction (`text` and/or `image` form-data) |
| `POST` | `/upload` | Upload training CSV to `uploads/` |
| `POST` / `GET` | `/train`, `/train/status`, `/model/comparison` | Background text model training & tournament metrics |
| `POST` / `GET` | `/image/train`, `/image/train/status` | Background visual model training (`train_image_model.py`) |
| `POST` | `/batch/predict` | Bulk CSV prediction |
| `GET` / `DELETE` | `/history/data`, `/history/delete/<id>`, `/history/clear` | Manage screening history |
| `GET` | `/dashboard/data`, `/evaluation/data` | Dashboard statistics & model evaluation metrics |
| `GET` / `POST` / `DELETE` | `/users/data`, `/users/add`, `/users/analyze`, `/users/posts/<id>`, `/users/delete/<id>` | MoodFeed™ user profiles & post tracking |
| `GET` | `/feed/data`, `/feed/simulate/cards?group=<id>` | MoodFeed™ cluster configs & simulated feed cards |

---

## Setup & Running

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Start the Application
- **Windows one-click**: Run `run.bat` (automatically detects `..\..\.venv` or creates a local `venv` and opens `http://127.0.0.1:5000/`).
- **Manual**:
  ```powershell
  python app.py
  ```
  Then open **http://127.0.0.1:5000/** in your browser.

### 3. Optional: Train the Visual Model
Place labeled images into `dataset_images/depressed/` and `dataset_images/normal/` (or use `download_dataset_images.py` with `duckduckgo_search` + `requests`), then run:
```powershell
python train_image_model.py
```
Or trigger training directly from the **Visual Affect Model** panel on the home page (`/`).

### 4. Run Tests
```powershell
python test_predictions.py   # Offline text prediction test cases (10 cases)
python test_heuristic.py     # Live API tests against http://127.0.0.1:5000/predict
python test_image_model.py   # Image feature pipeline test (requires dataset_images/)
```
