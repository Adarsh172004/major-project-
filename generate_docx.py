import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = docx.Document()

# Set page margins to standard IEEE format (0.75 top, 1.0 bottom, 0.625 sides)
for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(0.625)
    section.right_margin = Inches(0.625)

def set_font(run, name='Times New Roman', size_pt=10, bold=False, italic=False, color_rgb=(0, 0, 0)):
    run.font.name = name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

# Paper Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_title = p_title.add_run('MindScan AI: A Multimodal AI Framework for Depression Detection and Therapeutic Reverse-Feed Recommendation from Social Media\n')
set_font(r_title, size_pt=18, bold=True)

# Columnar Authors Block (IEEE standard multi-column table format)
table = doc.add_table(rows=2, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = 'Table Grid'

authors_data = [
    [
        ('1', 'st', 'Amitesh Kumar Singh', 'Department of Computer Science & Engineering\nKrishna Institute of Engineering & Technology (KIET)\nGhaziabad, Delhi-NCR, Uttar Pradesh, India'),
        ('2', 'nd', 'Anushk Kumar Raj', 'Department of Computer Science & Engineering\nKrishna Institute of Engineering & Technology (KIET)\nGhaziabad, Delhi-NCR, Uttar Pradesh, India'),
        ('3', 'rd', 'Ayush Kumar Mishra', 'Department of Computer Science & Engineering\nKrishna Institute of Engineering & Technology (KIET)\nGhaziabad, Delhi-NCR, Uttar Pradesh, India')
    ],
    [
        ('4', 'th', 'Shivam Verma', 'Department of Computer Science & Engineering\nKrishna Institute of Engineering & Technology (KIET)\nGhaziabad, Delhi-NCR, Uttar Pradesh, India'),
        ('5', 'th', 'Rahul Kumar Sharma', 'Department of Computer Science & Engineering\nKrishna Institute of Engineering & Technology (KIET)\nGhaziabad, Delhi-NCR, Uttar Pradesh, India\nrahulpccs1988@gmail.com'),
        None
    ]
]

for r_idx, row in enumerate(authors_data):
    for c_idx, item in enumerate(row):
        cell = table.cell(r_idx, c_idx)
        cell.width = Inches(2.15)
        if item is not None:
            prefix, sup, name, affil = item
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            
            r_p = p.add_run(prefix)
            set_font(r_p, size_pt=9.5, bold=True)
            
            r_s = p.add_run(sup)
            set_font(r_s, size_pt=7.5, bold=True)
            r_s.font.superscript = True
            
            r_n = p.add_run(' ' + name + '\n')
            set_font(r_n, size_pt=9.5, bold=True)
            
            r_a = p.add_run(affil)
            set_font(r_a, size_pt=8, italic=True)

# Add small spacing between author table and abstract
p_space = doc.add_paragraph()
p_space.paragraph_format.space_before = Pt(4)
p_space.paragraph_format.space_after = Pt(2)

# Abstract (Under 200 words, zero bold text)
p_abs = doc.add_paragraph()
p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
r_absh = p_abs.add_run('Abstract—')
set_font(r_absh, size_pt=9.5, bold=True, italic=True)
r_abst = p_abs.add_run('Mental health disorders represent an escalating global challenge, with social media serving as an uninhibited canvas for individuals expressing emotional distress. Existing computational screening frameworks rely primarily on unidirectional textual classification, ignoring visual context and failing to deliver meaningful interventions post-detection. In this paper, we propose MindScan AI, an interpretable multimodal framework that couples linguistic analysis, visual psychophysical cues, and an automated closed-loop intervention engine designated as MoodFeed. For textual classification, an automated tournament across competitive linear models demonstrates that Stochastic Gradient Descent with modified Huber loss achieves an optimal F1-score of 99.77% and recall of 99.86% on 39,142 posts. For visual analysis, a 40-dimensional handcrafted feature vector capturing luminance, saturation, color-channel warmth, Laplacian sharpness, and Shannon entropy yields a 75.86% F1-score via an SVM-RBF kernel. A calibrated late-fusion mechanism (70% text, 30% image) maps multimodal inputs onto a five-tier clinical risk continuum alongside a six-dimensional emotional decomposition. MindScan AI introduces MoodFeed, an algorithmic reverse-feed recommender that suppresses depressive doomscrolling content and dynamically injects therapeutic, grounding, and crisis-intervention resources. The architecture is deployed via an asynchronous, lightweight web framework, offering scalable real-time psychiatric triage while preserving user privacy and clinical boundaries.')
set_font(r_abst, size_pt=9.5, bold=False, italic=True)

# Keywords
p_key = doc.add_paragraph()
p_key.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
r_keyh = p_key.add_run('Keywords—')
set_font(r_keyh, size_pt=9.5, bold=True, italic=True)
r_keyt = p_key.add_run('Multimodal Machine Learning, Depression Detection, Natural Language Processing, Computer Vision, MoodFeed, Emotion Classification, Reverse-Feed Recommendation, Mental Health Informatics.')
set_font(r_keyt, size_pt=9.5, italic=True)

def add_heading(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_font(r, size_pt=10, bold=True)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)

def add_subheading(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_font(r, size_pt=10, bold=True, italic=True)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)

def add_para(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    set_font(r, size_pt=10)
    p.paragraph_format.first_line_indent = Inches(0.2)
    p.paragraph_format.space_after = Pt(4)

# Section I
add_heading('I. INTRODUCTION')
add_para('Affective disorders, particularly major depressive disorder (MDD) and generalized anxiety disorder, affect over 300 million individuals globally, according to the World Health Organization [20]. Conventional diagnostic methodologies remain constrained by social stigma, clinical scarcity, and the retrospective nature of clinical interviews and self-report questionnaires (e.g., PHQ-9, BDI). Conversely, the ubiquity of social media platforms has cultivated an organic repository of user-generated content where individuals continuously document daily thoughts, affective transitions, and emotional vulnerabilities.')
add_para('Computational approaches leveraging Natural Language Processing (NLP) and Machine Learning (ML) have demonstrated substantial promise in identifying depression biomarkers from online textual discourse [1]–[3]. However, modern literature exhibits three critical systemic limitations: (1) Unimodal Narrowness: analyzing text exclusively while ignoring visual cues; (2) Overfitting in Deep Architectures: excessive latency and resource demands; and (3) Absence of Post-Detection Actionability: halting at binary classification without intervention, enabling depressive doomscrolling feedback loops.')
add_para('To resolve these limitations, this paper presents MindScan AI, a lightweight, multimodal framework that unifies: (i) an automated multi-classifier tournament with negation-preserving feature engineering; (ii) a 40-dimensional psychological visual feature extractor; (iii) a 5-tier severity continuum spanning Minimal to Severe risk with a 6-dimensional emotional decomposition; and (iv) MoodFeed™, a novel therapeutic reverse-feed recommendation paradigm that transforms passive detection into active digital intervention.')

# Section II
add_heading('II. RELATED WORK')
add_para('Social-media-based mental health monitoring has evolved rapidly. De Choudhury et al. [1] pioneered predictive behavioral modeling on Twitter, identifying behavioral indices such as posting volume, affective valence, and social engagement metrics. Coppersmith et al. [2], [16] demonstrated that linguistic patterns in social discourse reveal quantifiable signals of depression and PTSD. Phiri et al. [3] conducted a comprehensive meta-analysis across 36 studies, confirming statistically significant correlations between online linguistic features and clinical depression while warning of substantial model heterogeneity across diverse datasets.')
add_para('In text representation, traditional Bag-of-Words and TF-IDF representations remain robust baselines for high-dimensional, sparse text categorization [5], [6], [17]. Linear Support Vector Machines (LinearSVC) and Logistic Regression have been shown by Joachims [6], [8] and Pedregosa et al. [10] to achieve state-of-the-art generalization bounds in high-dimensional text classification. In visual affect recognition, Reece and Danforth [15] established that depressed individuals systematically share photographs with altered color palettes—specifically lower saturation, diminished luminance, and increased blue/cool chromatic shifts.')

# Section III
add_heading('III. PROPOSED METHODOLOGY AND ARCHITECTURE')
add_para('The MindScan AI architecture is structured into a sequential, six-stage pipeline: Ingestion, Preprocessing, Feature Extraction, Model Tournament & Classification, Multimodal Late Fusion, and Severity Mapping & MoodFeed™ Recommendation.')

if os.path.exists('paper_assets/fig_architecture.png'):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_picture('paper_assets/fig_architecture.png', width=Inches(6.5))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_c = p_cap.add_run('Fig. 1. High-level system architecture of MindScan AI, detailing parallel text and visual analysis branches, weighted multimodal late fusion, 6-dimensional emotion decomposition, and the MoodFeed™ therapeutic reverse-feed recommendation engine.')
    set_font(r_c, size_pt=8, italic=True)

add_subheading('A. Text Preprocessing and Negation Preservation')
add_para('Social media text exhibits heavy noise and contractions. Conventional NLP pipelines indiscriminately eliminate stopwords; however, words such as not, never, no, and without invert psychological valence. Our preprocessing module expands contractions systematically using a deterministic dictionary (e.g., cannot, I am), normalizes typography, collapses whitespace, and preserves critical negation tokens.')

add_subheading('B. Text Representation via Sublinear TF-IDF')
add_para('Normalized text is projected using Term Frequency-Inverse Document Frequency (TF-IDF) with unigrams and bigrams (ngram_range = (1, 2)) to capture semantic context. Sublinear term-frequency scaling is applied, capping vocabulary at 10,000 features with min_df = 2.')

add_subheading('C. Dynamic Model Tournament Pipeline')
add_para('Four competitive linear models are trained and evaluated: (1) Logistic Regression with SAGA solver and balanced weights; (2) Multinomial Naive Bayes with alpha = 0.1; (3) Linear Support Vector Machine with calibrated probabilities; and (4) Stochastic Gradient Descent (SGD) with modified Huber loss. The model maximizing macro F1-score is automatically selected.')

add_subheading('D. Heuristic Crisis Override Safety Guard')
add_para('To prevent fatal Type II false negatives on emergency crises, an active heuristic scanner checks for suicidal phrases (immediately assigning 0.97 severity) and persistent depressive patterns (0.90 baseline), blending 80% heuristic and 20% ML score when clear distress signals occur.')

add_subheading('E. Visual Feature Extraction (40 Dimensions)')
add_para('Images are standardized to 128x128 pixels. A 40-dimensional handcrafted feature vector is extracted across seven psychological categories: Luminance & Brightness (5), Color Psychology & Saturation (8), Contrast & Dynamics (5), Laplacian Texture & Sharpness (5), Spatial Composition & Vignetting (7), Shannon Histogram Entropy (5), and Channel Imbalances (5). Classification is performed via an SVM-RBF kernel.')

add_subheading('F. Weighted Multimodal Late Fusion')
add_para('Fused confidence Sf is calculated via: Sf = 0.70 St + 0.30 Si when both modalities are present, reflecting the primary semantic weight of textual admissions supported by visual context.')

add_subheading('G. Severity Continuum and 6-Dimensional Emotion Profiling')
add_para('The fused score is mapped across five clinical risk tiers: Minimal Risk (<0.20), Low Risk (0.20-0.39), Moderate Risk (0.40-0.59), High Risk (0.60-0.79), and Severe Risk (>=0.80). Text is decomposed across six affective dimensions: Sadness, Anxiety, Hopelessness, Loneliness, Anger, and Numbness.')

# Section IV
add_heading('IV. THE MOODFEED™ INTERVENTION ENGINE')
add_para('Rather than terminating at passive prediction, MindScan AI introduces MoodFeed™, a closed-loop therapeutic reverse-feed recommendation algorithm. Users are clustered into five delivery tiers based on moving average severity:')
add_para('• Group 0 (Crisis Support): Suppresses negative news; serves 30% Box-Breathing exercises, 25% calm nature landscapes, 20% national 24/7 crisis resources (iCall India, Vandrevala Foundation), 15% ambient music, and 10% positive affirmations.')
add_para('• Group 1 (Mood Boost): Delivers 30% animal therapy, 25% cognitive reframing quotes, 20% comedy, and 15% feel-good stories.')
add_para('• Group 2 (Uplift Feed): Balances travel, comedy, creative arts, and constructive DIY projects.')
add_para('• Groups 3 & 4 (Balanced & Positive Continue): Maintains organic interest feeds with wellness nudges.')

# Section V
add_heading('V. EXPERIMENTAL SETUP AND EVALUATION')
add_para('Text evaluation used a benchmark dataset of 39,142 samples (18,190 Depressed, 20,952 Normal) with an 80:20 stratified split. Visual evaluation used 120 standardized images (60 Depressed, 60 Normal). Table I summarizes the text model comparison.')

# Table I
t1 = doc.add_table(rows=5, cols=5)
t1.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ['Candidate Model', 'Accuracy', 'Precision', 'Recall', 'F1-Score']
for j, h in enumerate(headers):
    cell = t1.cell(0, j)
    cell.text = h
    set_font(cell.paragraphs[0].runs[0], size_pt=9, bold=True)

data_t1 = [
    ['Logistic Regression', '99.45%', '99.34%', '99.48%', '99.41%'],
    ['Multinomial Naive Bayes', '93.61%', '93.22%', '93.02%', '93.12%'],
    ['Linear SVM', '99.76%', '99.62%', '99.86%', '99.74%'],
    ['SGD Classifier (Best)', '99.78%', '99.67%', '99.86%', '99.77%']
]
for i, row in enumerate(data_t1):
    for j, val in enumerate(row):
        cell = t1.cell(i+1, j)
        cell.text = val
        bold = (i == 3)
        set_font(cell.paragraphs[0].runs[0], size_pt=9, bold=bold)

p_t1_cap = doc.add_paragraph()
p_t1_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_tc = p_t1_cap.add_run('TABLE I. COMPARATIVE PERFORMANCE OF CANDIDATE TEXT MODELS (39,142 SAMPLES)')
set_font(r_tc, size_pt=8, bold=True)

add_para('SGD Classifier achieved the highest F1-score of 99.77% with an exceptional Recall of 99.86%, identifying 3,633 out of 3,638 depressed cases in testing with only 5 false negatives. The visual SVM-RBF model achieved 76.67% accuracy and 75.86% F1-score.')

if os.path.exists('paper_assets/fig_model_comparison.png'):
    doc.add_picture('paper_assets/fig_model_comparison.png', width=Inches(6.0))
    p_cap2 = doc.add_paragraph()
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c2 = p_cap2.add_run('Fig. 2. Benchmark performance comparison across candidate text models.')
    set_font(r_c2, size_pt=8, italic=True)

if os.path.exists('paper_assets/fig_cm_text.png'):
    doc.add_picture('paper_assets/fig_cm_text.png', width=Inches(3.2))
    p_cap3 = doc.add_paragraph()
    p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c3 = p_cap3.add_run('Fig. 3. Confusion matrix of the optimal text classifier (SGD Classifier).')
    set_font(r_c3, size_pt=8, italic=True)

if os.path.exists('paper_assets/fig_cm_img.png'):
    doc.add_picture('paper_assets/fig_cm_img.png', width=Inches(3.2))
    p_cap4 = doc.add_paragraph()
    p_cap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c4 = p_cap4.add_run('Fig. 4. Confusion matrix of the visual affect classifier (SVM-RBF).')
    set_font(r_c4, size_pt=8, italic=True)

# Section VI
add_heading('VI. DISCUSSION AND ETHICAL CONSIDERATIONS')
add_para('MindScan AI is strictly an assistive computational triage tool and does not provide clinical psychiatric diagnoses. The localized edge architecture avoids third-party cloud data transmission, ensuring data privacy and compliance.')

# Section VII
add_heading('VII. CONCLUSION AND FUTURE WORK')
add_para('This paper demonstrated MindScan AI, an interpretable multimodal framework achieving 99.78% accuracy and 99.77% F1-score on 39,142 posts, coupling automated detection with the therapeutic MoodFeed™ reverse-feed engine. Future work will investigate cross-lingual transformer embeddings and temporal user timeline modeling.')

# References
add_heading('REFERENCES')
refs = [
    '[1] M. De Choudhury, M. Gamon, S. Counts, and E. Horvitz, "Predicting depression via social media," in Proc. 7th Int. AAAI Conf. Weblogs Social Media (ICWSM), 2013, pp. 128–137.',
    '[2] G. Coppersmith, M. Dredze, and C. Harman, "Quantifying mental health signals in Twitter," in Proc. Workshop Comput. Linguistics Clin. Psychol., 2014, pp. 51–60.',
    '[3] T. Phiri et al., "Machine learning and artificial intelligence for the prediction of depression from social media: A systematic review and meta-analysis," J. Med. Internet Res., vol. 27, p. e55120, 2025.',
    '[4] S. J. Pan and Q. Yang, "A survey on transfer learning," IEEE Trans. Knowl. Data Eng., vol. 22, no. 10, pp. 1345–1359, Oct. 2010.',
    '[5] C. D. Manning, P. Raghavan, and H. Schütze, Introduction to Information Retrieval. Cambridge, U.K.: Cambridge Univ. Press, 2008.',
    '[6] T. Joachims, "Text categorization with support vector machines: Learning with many relevant features," in Proc. 10th Eur. Conf. Mach. Learn. (ECML), 1998, pp. 137–142.',
    '[7] A. McCallum and K. Nigam, "A comparison of event models for naive Bayes text classification," in AAAI-98 Workshop Learn. Text Categorization, 1998, pp. 41–48.',
    '[8] T. Joachims, "Making large-scale SVM learning practical," in Advances in Kernel Methods—Support Vector Learning, MIT Press, 1999, pp. 169–184.',
    '[9] J. H. Friedman, "Greedy function approximation: A gradient boosting machine," Ann. Statist., vol. 29, no. 5, pp. 1189–1232, 2001.',
    '[10] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," J. Mach. Learn. Res., vol. 12, pp. 2825–2830, 2011.',
    '[11] R. E. Schapire, "The strength of weak learnability," Mach. Learn., vol. 5, no. 2, pp. 197–227, 1990.',
    '[12] N. Cristianini and J. Shawe-Taylor, An Introduction to Support Vector Machines, Cambridge Univ. Press, 2000.',
    '[13] I. Goodfellow, Y. Bengio, and A. Courville, Deep Learning, MIT Press, 2016.',
    '[14] S. Bird, E. Klein, and E. Loper, Natural Language Processing with Python, O\'Reilly Media, 2009.',
    '[15] A. G. Reece and C. M. Danforth, "Instagram photos indicate predictive markers of depression," EPJ Data Sci., vol. 6, no. 1, p. 15, 2017.',
    '[16] G. Coppersmith et al., "From ADHD to SAD: Analyzing the language of mental health on Twitter," in Proc. 2nd Workshop Comput. Linguistics Clin. Psychol., 2015, pp. 1–10.',
    '[17] Y. Zhang, R. Jin, and Z.-H. Zhou, "Understanding bag-of-words model: A statistical framework," Int. J. Mach. Learn. Cybern., vol. 1, pp. 43–52, 2010.',
    '[18] T. Hastie, R. Tibshirani, and J. Friedman, The Elements of Statistical Learning, 2nd ed. Springer, 2009.',
    '[19] P. Geurts, D. Ernst, and L. Wehenkel, "Extremely randomized trees," Mach. Learn., vol. 63, no. 1, pp. 3–42, 2006.',
    '[20] World Health Organization, World Mental Health Report: Transforming Mental Health for All, Geneva: WHO, 2022.'
]

for ref in refs:
    p_r = doc.add_paragraph()
    p_r.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p_r.add_run(ref)
    set_font(r, size_pt=8)
    p_r.paragraph_format.left_indent = Inches(0.2)
    p_r.paragraph_format.first_line_indent = Inches(-0.2)
    p_r.paragraph_format.space_after = Pt(2)

doc_path = 'MindScan_AI_IEEE_Paper.docx'
doc.save(doc_path)
print(f'SUCCESS: DOCX created at {doc_path} (Size: {os.path.getsize(doc_path):,} bytes)')
