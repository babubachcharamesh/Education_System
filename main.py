"""
EDUCATION SYSTEMS: A JOURNEY THROUGH 5,000 YEARS
A comprehensive Streamlit webapp by Assistant
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime
import random

# Configure page
st.set_page_config(
    page_title="Education Through Time | 5,000 Years of Learning",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Inter:wght@300;400;600;800&family=Playfair+Display:ital,wght@0,400;0,700;1,400&display=swap');
    
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }
    
    /* Typography */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        background: linear-gradient(90deg, #ffd700, #ff6b6b, #4ecdc4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .subtitle {
        font-family: 'Playfair Display', serif;
        font-style: italic;
        color: #a8a8a8;
        font-size: 1.2rem;
    }
    
    /* Cards */
    .edu-card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 25px;
        margin: 15px 0 25px 0;
        transition: all 0.4s ease;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    
    .edu-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 60px rgba(255,215,0,0.2);
        border-color: rgba(255,215,0,0.3);
    }
    
    .timeline-card {
        background: linear-gradient(135deg, rgba(255,215,0,0.1), rgba(78,205,196,0.1));
        border-left: 4px solid #ffd700;
        padding: 20px;
        margin: 10px 0;
        border-radius: 0 15px 15px 0;
    }
    
    /* Interactive Elements */
    .metric-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 10px 30px rgba(102,126,234,0.4);
    }
    
    .stat-highlight {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ffd700, #ff6b6b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Ancient Theme */
    .ancient-theme {
        background: linear-gradient(135deg, #8B4513 0%, #D2691E 50%, #CD853F 100%);
        color: #FFF8DC;
        border-radius: 15px;
        padding: 20px;
        border: 3px solid #DAA520;
    }
    
    /* Medieval Theme */
    .medieval-theme {
        background: linear-gradient(135deg, #2F4F4F 0%, #708090 50%, #778899 100%);
        color: #F5F5F5;
        border-radius: 15px;
        padding: 20px;
        border: 3px solid #C0C0C0;
        font-family: 'Cinzel', serif;
    }
    
    /* Modern Theme */
    .modern-theme {
        background: linear-gradient(135deg, #191970 0%, #4169E1 50%, #1E90FF 100%);
        color: #F0F8FF;
        border-radius: 15px;
        padding: 20px;
        border: 3px solid #00BFFF;
    }
    
    /* Future Theme */
    .future-theme {
        background: linear-gradient(135deg, #000428 0%, #004e92 50%, #000428 100%);
        color: #00ffff;
        border-radius: 15px;
        padding: 20px;
        border: 3px solid #00ffff;
        box-shadow: 0 0 30px rgba(0,255,255,0.3);
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 12px;
    }
    ::-webkit-scrollbar-track {
        background: #1a1a2e;
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #ffd700, #ff6b6b);
        border-radius: 6px;
    }
    
    /* Animations */
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 20px rgba(255,215,0,0.5); }
        50% { box-shadow: 0 0 40px rgba(255,215,0,0.8); }
    }
    
    .glow-effect {
        animation: glow 3s infinite;
    }
    
    /* Table Styles */
    .styled-table {
        border-collapse: collapse;
        width: 100%;
        background: rgba(255,255,255,0.05);
        border-radius: 10px;
        overflow: hidden;
    }
    .styled-table th {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 15px;
        text-align: left;
        font-family: 'Cinzel', serif;
    }
    .styled-table td {
        padding: 12px;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    .styled-table tr:hover {
        background: rgba(255,215,0,0.1);
    }
    
    /* Quote Block */
    .quote-block {
        border-left: 5px solid #ffd700;
        padding: 20px;
        margin: 40px 0;
        background: rgba(255,215,0,0.05);
        font-family: 'Playfair Display', serif;
        font-style: italic;
        font-size: 1.3rem;
        color: #e0e0e0;
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 15px 30px;
        font-weight: 600;
        transition: all 0.3s;
        box-shadow: 0 4px 15px rgba(102,126,234,0.4);
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 25px rgba(102,126,234,0.6);
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.05);
        border-radius: 10px;
        font-family: 'Cinzel', serif;
        color: #ffd700 !important;
    }
    
    /* Success/Info/Warning Boxes */
    .success-box {
        background: linear-gradient(135deg, rgba(0,255,0,0.1), rgba(0,255,0,0.05));
        border: 1px solid #00ff00;
        border-radius: 10px;
        padding: 15px;
    }
    .info-box {
        background: linear-gradient(135deg, rgba(0,191,255,0.1), rgba(0,191,255,0.05));
        border: 1px solid #00bfff;
        border-radius: 10px;
        padding: 15px;
    }
    .warning-box {
        background: linear-gradient(135deg, rgba(255,165,0,0.1), rgba(255,165,0,0.05));
        border: 1px solid #ffa500;
        border-radius: 10px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# COMPREHENSIVE DATASETS
# ============================================

# Timeline data
TIMELINE_DATA = {
    "Ancient Era (3500 BCE - 500 CE)": [
        {
            "year": "3500 BCE",
            "title": "Sumerian Cuneiform",
            "location": "Mesopotamia",
            "event": "First writing system developed; Edubba (scribal schools) established",
            "impact": "Created professional scribal class; enabled complex administration",
            "students": "~1% of population (elite males only)",
            "duration": "7-12 years",
            "key_subjects": "Cuneiform, mathematics, astronomy, law, literature"
        },
        {
            "year": "3200 BCE",
            "title": "Egyptian Hieroglyphics",
            "location": "Ancient Egypt",
            "event": "Formal scribal education in temple schools (Per-Ankh)",
            "impact": "Preserved religious and administrative knowledge for 3,000 years",
            "students": "Sons of nobility and priests",
            "duration": "7-12 years (scribes), extended for priests",
            "key_subjects": "Hieroglyphics, hieratic, mathematics, medicine, astronomy"
        },
        {
            "year": "2600 BCE",
            "title": "Edubba Systematized",
            "location": "Sumer/Babylon",
            "event": "Standardized scribal curriculum with Tetrad and Decad",
            "impact": "First standardized curriculum in history",
            "students": "Elite males only",
            "duration": "8-12 years",
            "key_subjects": "Cuneiform, Sumerian-Akkadian bilingualism, mathematics, literature"
        },
        {
            "year": "1046 BCE",
            "title": "Zhou Dynasty Six Arts",
            "location": "China",
            "event": "Liù Yì (Six Arts): Rites, Music, Archery, Charioteering, Calligraphy, Mathematics",
            "impact": "Holistic education model lasting 3,000 years",
            "students": "Sons of nobility",
            "duration": "15+ years",
            "key_subjects": "Rites, music, archery, charioteering, calligraphy, mathematics"
        },
        {
            "year": "800 BCE",
            "title": "Vedic Gurukul System",
            "location": "India",
            "event": "Residential education with guru; oral transmission of Vedas",
            "impact": "Preserved sacred knowledge through strict memorization",
            "students": "Brahmins (age 6), Kshatriyas (age 8), Vaishyas (age 11)",
            "duration": "12-36 years (Vasu/Rudra/Aditya levels)",
            "key_subjects": "Four Vedas, six Vedangas, philosophy, medicine, astronomy, mathematics"
        },
        {
            "year": "551 BCE",
            "title": "Confucius' Private Teaching",
            "location": "China",
            "event": "Confucius establishes private school; 'Education for all without discrimination'",
            "impact": "Democratized education; meritocratic philosophy",
            "students": "3,000+ disciples, including commoners like Yan Hui",
            "duration": "Variable",
            "key_subjects": "Five Classics, ethics, philosophy, governance"
        },
        {
            "year": "387 BCE",
            "title": "Plato's Academy",
            "location": "Athens, Greece",
            "event": "First institution of higher learning; Socratic method",
            "impact": "Foundation of Western philosophical education; lasted 900 years",
            "students": "Elite males and select females (Lastheneia, Axiothea)",
            "duration": "10-15 years",
            "key_subjects": "Mathematics, dialectic, natural philosophy, ethics, political philosophy"
        },
        {
            "year": "335 BCE",
            "title": "Aristotle's Lyceum",
            "location": "Athens, Greece",
            "event": "Peripatetic school emphasizing empirical research",
            "impact": "Systematic scientific inquiry; comprehensive curriculum",
            "students": "Including Alexander the Great",
            "duration": "Extended research periods",
            "key_subjects": "Logic, physics, biology, ethics, politics, metaphysics, rhetoric, poetics"
        },
        {
            "year": "5th Century CE",
            "title": "Nalanda University",
            "location": "India",
            "event": "World's first residential university established",
            "impact": "10,000 students, 2,000 teachers; international center of learning",
            "students": "Global (China, Korea, Japan, Tibet)",
            "duration": "Variable; rigorous entrance exams",
            "key_subjects": "Buddhist studies, logic, medicine, astronomy, mathematics, arts"
        }
    ],
    "Medieval Era (500-1500 CE)": [
        {
            "year": "529 CE",
            "title": "Benedictine Monastic Schools",
            "location": "Monte Cassino, Italy",
            "event": "Rule of St. Benedict establishes systematic monastic education",
            "impact": "Preserved classical learning through Dark Ages",
            "students": "Monastic novices",
            "duration": "Lifetime (progressive vows)",
            "key_subjects": "Trivium, quadrivium, scripture, patristics"
        },
        {
            "year": "780 CE",
            "title": "Carolingian Renaissance",
            "location": "Frankish Empire",
            "event": "Charlemagne and Alcuin establish palace schools and cathedral schools",
            "impact": "Revival of learning; standardized curriculum",
            "students": "Nobility and clergy",
            "duration": "Variable",
            "key_subjects": "Seven liberal arts, theology, administration"
        },
        {
            "year": "1088",
            "title": "University of Bologna",
            "location": "Italy",
            "event": "First university; student-governed corporation",
            "impact": "Model for European universities; legal education",
            "students": "International (student guild)",
            "duration": "5-7 years for doctorate",
            "key_subjects": "Civil law, canon law, liberal arts"
        },
        {
            "year": "c. 1150",
            "title": "University of Paris",
            "location": "France",
            "event": "Master-governed university; theological supremacy",
            "impact": "Scholasticism; theological education model",
            "students": "International clerics",
            "duration": "6-10 years for theology",
            "key_subjects": "Arts (trivium/quadrivium), theology, law, medicine"
        },
        {
            "year": "1209",
            "title": "University of Cambridge",
            "location": "England",
            "event": "Collegiate system established",
            "impact": "Residential learning communities; tutorial system",
            "students": "English and international",
            "duration": "4-6 years",
            "key_subjects": "Liberal arts, theology, later natural sciences"
        },
        {
            "year": "1378-1446",
            "title": "Vittorino da Feltre's Casa Giocosa",
            "location": "Mantua, Italy",
            "event": "First humanist school; 'Pleasant House'",
            "impact": "Holistic education; physical and intellectual development",
            "students": "Nobility including Gonzaga children; sliding fee scale",
            "duration": "Childhood through adolescence",
            "key_subjects": "Classical languages, mathematics, music, physical education, religion"
        },
        {
            "year": "1540",
            "title": "Jesuit Order Founded",
            "location": "Global",
            "event": "Society of Jesus established for education and missionary work",
            "impact": "800+ colleges worldwide; Ratio Studiorum (1599)",
            "students": "Catholic and converted students globally",
            "duration": "Structured 13+ year progression",
            "key_subjects": "Classics, rhetoric, philosophy, theology, sciences"
        }
    ],
    "Modern Era (1500-1945)": [
        {
            "year": "1763",
            "title": "Prussian General School Regulation",
            "location": "Prussia",
            "event": "First national, compulsory, tax-funded education system",
            "impact": "Template for modern mass education; military-civilian integration",
            "students": "All children ages 5-13",
            "duration": "8 years compulsory",
            "key_subjects": "Reading, writing, arithmetic, religion, music, duty/discipline"
        },
        {
            "year": "1837-1848",
            "title": "Horace Mann's Common Schools",
            "location": "Massachusetts, USA",
            "event": "12 Annual Reports; teacher training; state oversight",
            "impact": "American public education system; 'Common School' model",
            "students": "All children regardless of class",
            "duration": "8+ years",
            "key_subjects": "3 Rs, geography, history, music, physical education"
        },
        {
            "year": "1835",
            "title": "Macaulay's Minute on Education",
            "location": "British India",
            "event": "English education imposed; Oriental colleges defunded",
            "impact": "Creation of anglicized elite; devaluation of indigenous knowledge",
            "students": "Elite Indians for colonial administration",
            "duration": "English-medium schooling",
            "key_subjects": "English literature, European history, Western science, Christianity"
        },
        {
            "year": "1872",
            "title": "Meiji Gakusei",
            "location": "Japan",
            "event": "Fundamental Code of Education; universal compulsory schooling",
            "impact": "Rapid modernization; 90%+ literacy within decades",
            "students": "All children; foreign teachers hired",
            "duration": "8 years elementary; expanded secondary",
            "key_subjects": "Reading, writing, mathematics, science, history, geography, morals"
        },
        {
            "year": "1896",
            "title": "Dewey's Laboratory School",
            "location": "Chicago, USA",
            "event": "Progressive education; learning by doing",
            "impact": "Child-centered pedagogy; experiential learning movement",
            "students": "Mixed ages; diverse backgrounds",
            "duration": "Continuous through adolescence",
            "key_subjects": "Integrated curriculum through practical activities"
        },
        {
            "year": "1907",
            "title": "Montessori's Casa dei Bambini",
            "location": "Rome, Italy",
            "event": "Scientific pedagogy; prepared environment",
            "impact": "Child autonomy; sensory education; global movement",
            "students": "3-6 years initially; expanded to all ages",
            "duration": "3-year cycles",
            "key_subjects": "Practical life, sensorial, mathematics, language, cultural studies"
        },
        {
            "year": "1919",
            "title": "Waldorf School Founded",
            "location": "Stuttgart, Germany",
            "event": "Steiner's anthroposophical education for factory workers' children",
            "impact": "Holistic development; 7-year cycles; arts integration",
            "students": "All social classes; mixed abilities",
            "duration": "12+ years (kindergarten through high school)",
            "key_subjects": "Main lesson blocks, eurythmy, handwork, music, sciences"
        }
    ],
    "Contemporary Era (1945-Present)": [
        {
            "year": "1948",
            "title": "Universal Declaration of Human Rights",
            "location": "Global (UN)",
            "event": "Article 26: Education as fundamental human right",
            "impact": "Legal foundation for universal education; UNESCO mandate",
            "students": "All humans",
            "duration": "Lifelong",
            "key_subjects": "Fundamental education for all"
        },
        {
            "year": "1960s-Present",
            "title": "Finnish Education Model",
            "location": "Finland",
            "event": "Equity-focused, trust-based, no standardized testing",
            "impact": "Consistently top PISA; teacher autonomy; well-being priority",
            "students": "100% of population; no private schools",
            "duration": "Comprehensive 9 years; upper secondary tracked",
            "key_subjects": "Broad curriculum with phenomenon-based learning"
        },
        {
            "year": "1965-Present",
            "title": "Singapore Meritocratic System",
            "location": "Singapore",
            "event": "Bilingual, high-stakes testing, streaming by ability",
            "impact": "Top global performance; economic development through human capital",
            "students": "All citizens; intense competition",
            "duration": "6 years primary; 4-5 years secondary; 2-3 years post-secondary",
            "key_subjects": "English, mother tongue, mathematics, sciences, humanities"
        },
        {
            "year": "2024",
            "title": "AI Education Revolution",
            "location": "Global",
            "event": "86% of college students use AI; personalized learning systems",
            "impact": "End of one-size-fits-all; continuous adaptation; lifelong learning",
            "students": "All ages, all levels",
            "duration": "Lifelong, just-in-time",
            "key_subjects": "AI literacy, critical thinking, creativity, adaptability"
        }
    ]
}

# Detailed civilization data
CIVILIZATION_DATA = {
    "Mesopotamia": {
        "period": "3500 BCE - 612 BCE",
        "location": "Sumer, Akkad, Babylon, Assyria",
        "system_name": "Edubba (House of Tablets)",
        "key_features": [
            "First formal schools in history (c. 2600 BCE)",
            "Cuneiform script on clay tablets",
            "Strictly elite male education",
            "Rigorous memorization and copying",
            "Physical punishment standard",
            "Bilingual Sumerian-Akkadian training"
        ],
        "curriculum": {
            "Primary": "Cuneiform signs, basic arithmetic, lexical lists",
            "Intermediate": "Tetrad (4 foundational compositions)",
            "Advanced": "Decad (10 complex texts), mathematics, astronomy, law, medicine"
        },
        "teaching_methods": [
            "Repetitive copying on clay tablets",
            "Oral recitation and memorization",
            "Dictation by master scribes",
            "Physical discipline for errors",
            "Apprenticeship in administrative offices"
        ],
        "daily_schedule": {
            "Dawn": "Morning classes begin",
            "Morning": "Copying and memorization",
            "Midday": "Mathematical calculations",
            "Afternoon": "Advanced composition",
            "Evening": "Review and preparation"
        },
        "outcomes": "Scribes became administrators, priests, military officers; literacy = power",
        "legacy": "First standardized curriculum; template for bureaucratic education",
        "literacy_rate": "<1% (elite only)",
        "duration": "7-12 years"
    },
    "Ancient Egypt": {
        "period": "3200 BCE - 30 BCE",
        "location": "Nile Valley",
        "system_name": "Per-Ankh (House of Life)",
        "key_features": [
            "Hieroglyphic, hieratic, and demotic scripts",
            "Dual track: scribal schools and priestly colleges",
            "Extreme prestige of scribal profession",
            "Medical and astronomical specialization",
            "Hereditary positions with rare exceptions"
        ],
        "curriculum": {
            "Scribal Track": "Hieroglyphics, hieratic, mathematics, accounting, legal documents",
            "Priestly Track": "Theology, medicine, astronomy, ritual performance, temple management"
        },
        "teaching_methods": [
            "Copying on ostraca (pottery shards) before papyrus",
            "Strict memorization of classical texts",
            "Observation of natural phenomena",
            "Apprenticeship under master scribes",
            "Physical discipline ('teach' = 'beat')"
        ],
        "daily_schedule": {
            "Dawn": "Temple rituals and prayers",
            "Morning": "Writing practice and text copying",
            "Midday": "Mathematical and astronomical study",
            "Afternoon": "Medical or legal specialization",
            "Evening": "Memorization and recitation"
        },
        "outcomes": "Scribes exempt from taxes and manual labor; advised pharaohs",
        "legacy": "3,000 years of continuous educational tradition; preserved knowledge through dynasties",
        "literacy_rate": "<1% (elite males)",
        "duration": "7-12 years (scribes), extended for priests"
    },
    "Ancient China": {
        "period": "1046 BCE - 1905 CE",
        "location": "Zhou, Qin, Han, Tang, Song, Ming, Qing dynasties",
        "system_name": "Six Arts / Imperial Examination System",
        "key_features": [
            "Liù Yì (Six Arts): Rites, Music, Archery, Charioteering, Calligraphy, Mathematics",
            "Confucian meritocratic philosophy",
            "Keju examination system (581-1905 CE)",
            "Longest-lasting education system (3,000 years)",
            "Cultural unification across vast territory"
        ],
        "curriculum": {
            "Elementary": "Calligraphy, memorization of classics, basic mathematics",
            "Advanced": "Five Classics, Four Books, essay composition, poetry, policy analysis",
            "Examination": "Eight-legged essay, policy questions, calligraphy presentation"
        },
        "teaching_methods": [
            "Rote memorization of Confucian classics",
            "Calligraphy practice (moral and artistic)",
            "Recitation and public performance",
            "Examination preparation academies",
            "Self-cultivation through study"
        ],
        "daily_schedule": {
            "Pre-dawn": "Morning study and memorization",
            "Morning": "Classical text recitation",
            "Midday": "Calligraphy practice",
            "Afternoon": "Essay composition and critique",
            "Evening": "Review and preparation for examinations"
        },
        "outcomes": "Scholar-officials (mandarins) governed empire; social mobility through merit",
        "legacy": "Meritocratic civil service model adopted globally; emphasis on education as moral cultivation",
        "literacy_rate": "5-10% (male elite); examination candidates ~1%",
        "duration": "15+ years for examination success"
    },
    "Ancient India": {
        "period": "5000 BCE - 1200 CE",
        "location": "Indus Valley, Gangetic Plain, Deccan",
        "system_name": "Gurukul / University System",
        "key_features": [
            "Gurukul: residential guru-shishya relationship",
            "Oral transmission of Vedas (Shruti)",
            "Major universities: Taxila, Nalanda, Vikramashila",
            "Caste-based access (Brahmin, Kshatriya, Vaishya)",
            "Holistic: intellectual, physical, spiritual, practical"
        ],
        "curriculum": {
            "Vedic": "Four Vedas, six Vedangas, Upanishads, philosophy",
            "Secular": "Mathematics (Ganita), astronomy (Jyotisha), medicine (Ayurveda), political science (Arthashastra)",
            "Practical": "Agriculture, animal husbandry, crafts, warfare",
            "Spiritual": "Yoga, meditation, ethics, dharma"
        },
        "teaching_methods": [
            "Oral memorization and recitation",
            "Guru-shishya parampara (lineage)",
            "Debate and discussion (Shastrartha)",
            "Observation of nature",
            "Apprenticeship and daily chores",
            "Initiation rites and testing"
        ],
        "daily_schedule": {
            "Pre-dawn (Brahma Muhurta)": "Waking, meditation, morning rituals",
            "Morning": "Vedic recitation, fire rituals (Yajna)",
            "Midday": "Main lessons with guru",
            "Afternoon": "Debate, discussion, practical skills",
            "Evening": "Chores, physical training, evening meditation"
        },
        "outcomes": "Brahmins as priests and teachers; Kshatriyas as rulers; Vaishyas as merchants",
        "legacy": "Nalanda model influenced Asian education; yoga and meditation practices global",
        "literacy_rate": "Variable by caste; Brahmin males ~50%",
        "duration": "12-48 years (Vasu/Rudra/Aditya levels)"
    },
    "Ancient Greece": {
        "period": "800 BCE - 146 BCE",
        "location": "Athens, Sparta, Greek city-states",
        "system_name": "Paideia (Cultivation)",
        "key_features": [
            "Athens: Liberal education for citizenship",
            "Sparta: Military training for warriors",
            "Sophists: Professional teachers of rhetoric",
            "Plato's Academy (387 BCE): First higher institution",
            "Aristotle's Lyceum (335 BCE): Empirical research"
        ],
        "curriculum": {
            "Athenian": "Grammar, music, gymnastics (primary); rhetoric, philosophy, science (secondary)",
            "Spartan": "Military training, endurance, stealth, warfare",
            "Academy": "Mathematics, dialectic, natural philosophy, ethics, political philosophy",
            "Lyceum": "Logic, physics, biology, ethics, politics, rhetoric, poetics"
        },
        "teaching_methods": [
            "Socratic questioning (elenchus)",
            "Dialogue and debate",
            "Physical training integrated with intellectual",
            "Observation and classification (Aristotle)",
            "Rhetorical performance and declamation"
        ],
        "daily_schedule": {
            "Athens": "Morning: academic instruction; Afternoon: gymnastics; Evening: symposia (discussion)",
            "Sparta": "Constant military training from age 7",
            "Academy": "Morning: mathematical research; Afternoon: philosophical dialogue",
            "Lyceum": "Peripatetic (walking) lectures and research"
        },
        "outcomes": "Citizens for democracy (Athens); warriors for state (Sparta); philosophers for knowledge",
        "legacy": "Western educational philosophy; Socratic method; liberal arts concept",
        "literacy_rate": "Athens: 10-20% (male citizens); Sparta: functional literacy for command",
        "duration": "7-20 years depending on track"
    },
    "Medieval Europe": {
        "period": "500-1500 CE",
        "location": "Western and Central Europe",
        "system_name": "Monastic Schools / Universities",
        "key_features": [
            "Monasteries preserve classical learning",
            "Seven liberal arts: trivium and quadrivium",
            "University corporations (Bologna 1088, Paris c. 1150)",
            "Scholasticism: faith and reason integration",
            "Latin as universal academic language"
        ],
        "curriculum": {
            "Monastic": "Trivium (grammar, rhetoric, logic), Quadrivium (arithmetic, geometry, music, astronomy), Theology",
            "University": "Arts (foundation), then Theology, Law, or Medicine",
            "Cathedral": "Grammar, dialectic, rhetoric, computation"
        },
        "teaching_methods": [
            "Lectio: reading and commentary on authoritative texts",
            "Disputatio: structured debate",
            "Memorization of theological and philosophical arguments",
            "Manuscript copying and illumination",
            "Oral examination for degrees"
        ],
        "daily_schedule": {
            "Monastic": "Liturgical hours interspersed with study and labor",
            "University": "Morning lectures, afternoon disputations, evening preparation"
        },
        "outcomes": "Clergy, administrators, lawyers, physicians; preservation of classical knowledge",
        "legacy": "University structure, academic degrees, scholastic method, Gothic architecture of learning",
        "literacy_rate": "Clergy: 100%; Nobility: 10-20%; Commoners: <5%",
        "duration": "4-10 years for degrees"
    },
    "Islamic Golden Age": {
        "period": "750-1258 CE",
        "location": "Baghdad, Cordoba, Cairo, Samarkand",
        "system_name": "Madrasa / House of Wisdom",
        "key_features": [
            "Madrasas: formal theological and legal colleges",
            "House of Wisdom: translation and research center",
            "Preservation and expansion of Greek, Persian, Indian knowledge",
            "Ijaza: personal certification system",
            "Major contributions to mathematics, medicine, astronomy"
        ],
        "curriculum": {
            "Elementary": "Quran reading, Arabic grammar, basic arithmetic",
            "Madrasa": "Islamic jurisprudence (fiqh), theology (kalam), Arabic language, hadith, rhetoric",
            "Advanced": "Philosophy (falsafa), medicine, mathematics, astronomy, alchemy"
        },
        "teaching_methods": [
            "Oral transmission with isnad (chain of authority)",
            "Disputation and dialectic",
            "Observation and experimentation (medicine)",
            "Translation and commentary",
            "Personal mentorship (ijaza)"
        ],
        "daily_schedule": {
            "Morning": "Prayer and Quran recitation",
            "Mid-morning": "Legal and theological study",
            "Afternoon": "Disputation and discussion",
            "Evening": "Copying, research, preparation"
        },
        "outcomes": "Ulama (religious scholars), qadis (judges), physicians, scientists, administrators",
        "legacy": "Algebra, algorithms, Arabic numerals, medical canon, preserved Aristotle",
        "literacy_rate": "Urban males: 10-30% (higher than contemporary Europe)",
        "duration": "10-20 years for religious scholars"
    },
    "Pre-Columbian Americas": {
        "period": "2000 BCE - 1533 CE",
        "location": "Mesoamerica, Andes",
        "system_name": "Calmecac / Yachaywasi",
        "key_features": [
            "Maya: Calmecac temple schools for nobility",
            "Aztec: Dual system (Calmecac for nobles, Telpochcalli for commoners)",
            "Inca: State-controlled Yachaywasi; universal custody from age 5",
            "Quipu: knotted-string accounting system",
            "Ayllu: collective education through community labor"
        ],
        "curriculum": {
            "Maya": "Hieroglyphics, mathematics, astronomy, divination, ritual, medicine",
            "Aztec Noble": "Religion, history, writing, astronomy, law, military training",
            "Aztec Commoner": "Warfare, agriculture, craftsmanship, history through Cuicacalli",
            "Inca": "Quechua, quipu, administration, agriculture, collective labor (mit'a)"
        },
        "teaching_methods": [
            "Oral tradition and memorization",
            "Ritual ordeals and physical discipline",
            "Observation of nature (astronomy, agriculture)",
            "Apprenticeship in crafts and warfare",
            "State-controlled socialization"
        ],
        "daily_schedule": {
            "Maya/Aztec": "Morning rituals, academic instruction, physical training, evening ceremonies",
            "Inca": "State-assigned labor, administrative training, collective activities"
        },
        "outcomes": "Priests, administrators, warriors, craftsmen; state loyalty and collective identity",
        "legacy": "Astronomical precision, architectural engineering, state administration systems",
        "literacy_rate": "Elite only (Maya/Aztec); Inca used quipu accountants",
        "duration": "Variable; initiation rites marked transitions"
    },
    "African Traditional": {
        "period": "Pre-1500 CE - 1900 CE",
        "location": "Sub-Saharan Africa",
        "system_name": "Indigenous / Communal Education",
        "key_features": [
            "Holistic: physical, moral, spiritual, intellectual, social",
            "Oral literature: folktales, proverbs, epics, riddles",
            "Age-grade systems and initiation rites",
            "Vocational apprenticeship",
            "Community responsibility for education"
        ],
        "curriculum": {
            "Family": "Language, social etiquette, gender roles, moral foundations",
            "Community": "Agriculture/herding, crafts, oral literature, history, music, dance",
            "Initiation": "Adult responsibilities, sexual education, secret knowledge, citizenship"
        },
        "teaching_methods": [
            "Observation and imitation",
            "Participation in daily activities",
            "Oral performance and memorization",
            "Ritual ordeals and testing",
            "Elder mentorship and storytelling"
        ],
        "daily_schedule": {
            "Childhood": "Integrated with daily life and play",
            "Adolescence": "Intensive initiation training (weeks to years)",
            "Adulthood": "Continuous learning through community roles"
        },
        "outcomes": "Responsible adults integrated into community; preservation of cultural knowledge",
        "legacy": "Oral tradition preservation; community-based learning models; resilience through colonization",
        "literacy_rate": "N/A (oral cultures); Islamic regions developed literacy",
        "duration": "Lifelong, with intensive initiation periods"
    },
    "Prussia": {
        "period": "1763-1918",
        "location": "German states, later Germany",
        "system_name": "State Compulsory Education",
        "key_features": [
            "First national, compulsory, tax-funded system (1763)",
            "Military-civilian integration",
            "Three-tier structure (Volksschule, Realschule, Gymnasium)",
            "Abitur examination for university admission",
            "Teacher professionalization and normal schools"
        ],
        "curriculum": {
            "Primary": "Reading, writing, arithmetic, religion, music, duty",
            "Secondary Technical": "Mathematics, sciences, modern languages, commerce",
            "Secondary Academic": "Latin, Greek, mathematics, sciences, humanities"
        },
        "teaching_methods": [
            "Standardized state curriculum",
            "Discipline and order",
            "Memorization and recitation",
            "Examination preparation",
            "Military-style drill in some contexts"
        ],
        "daily_schedule": {
            "Morning": "Religious instruction and core subjects",
            "Midday": "Mathematics and languages",
            "Afternoon": "Physical education, music, practical skills"
        },
        "outcomes": "Literate population for military and industrial needs; model for global education",
        "legacy": "Template for modern mass education; compulsory schooling laws worldwide",
        "literacy_rate": "80%+ by 1900 (highest in world)",
        "duration": "8 years compulsory; extended for academic track"
    },
    "United States": {
        "period": "1837-Present",
        "location": "North America",
        "system_name": "Common School / Progressive / Modern",
        "key_features": [
            "Horace Mann's Common Schools (1837): universal, free, secular",
            "Progressive era: Dewey, child-centered learning",
            "GI Bill (1944): democratized higher education",
            "Civil Rights: desegregation and equity struggles",
            "Contemporary: standards movement, technology integration"
        ],
        "curriculum": {
            "19th Century": "3 Rs, moral instruction, American history",
            "Progressive": "Integrated curriculum, project-based learning",
            "Modern": "Core standards, STEM emphasis, standardized testing",
            "Contemporary": "Common Core, social-emotional learning, AI integration"
        },
        "teaching_methods": [
            "19th: Recitation, memorization, moral suasion",
            "Progressive: Learning by doing, democratic classrooms",
            "Modern: Direct instruction, standardized testing",
            "Contemporary: Blended learning, personalized instruction"
        ],
        "daily_schedule": {
            "Traditional": "6-8 hours, subject-separated, teacher-centered",
            "Progressive": "Flexible, integrated activities, child-paced",
            "Modern": "Standardized periods, standardized testing preparation"
        },
        "outcomes": "Mass literacy and higher education; ongoing equity challenges",
        "legacy": "Public education as democratic institution; global higher education model",
        "literacy_rate": "90%+ (functional); 59% high school graduation by 1950; 90%+ today",
        "duration": "12+ years compulsory; 4+ years higher education common"
    },
    "Finland": {
        "period": "1960s-Present",
        "location": "Northern Europe",
        "system_name": "Equity-Based Comprehensive System",
        "key_features": [
            "Equity over excellence: minimal between-school variation",
            "No standardized testing until matriculation (age 18)",
            "Teacher autonomy and trust",
            "Comprehensive 9-year basic education (no tracking)",
            "Play-based early childhood; late start (age 7)"
        ],
        "curriculum": {
            "Early Childhood": "Play-based, social skills, emergent literacy",
            "Basic Education": "Broad subjects, phenomenon-based learning, student welfare",
            "Upper Secondary": "Academic or vocational (equal status), modular, student-paced"
        },
        "teaching_methods": [
            "Phenomenon-based learning (interdisciplinary themes)",
            "Student-centered inquiry",
            "Minimal homework and standardized testing",
            "Collaborative teacher planning",
            "Continuous assessment through teacher observation"
        ],
        "daily_schedule": {
            "Short school days": "5-6 hours with frequent breaks",
            "Phenomenon blocks": "Extended periods for deep exploration",
            "Free meals and healthcare": "Integrated student welfare"
        },
        "outcomes": "Highest PISA scores with highest student well-being; teacher satisfaction",
        "legacy": "Global model for equity and well-being; counter to testing culture",
        "literacy_rate": "99%+; minimal achievement gaps",
        "duration": "Comprehensive 9 years; flexible upper secondary"
    },
    "Singapore": {
        "period": "1965-Present",
        "location": "Southeast Asia",
        "system_name": "Meritocratic High-Performance System",
        "key_features": [
            "Bilingualism: English + mother tongue (Mandarin/Malay/Tamil)",
            "High-stakes testing (PSLE, O-Levels, A-Levels)",
            "Streaming by academic ability (recently modified)",
            "Teacher professionalization and competitive selection",
            "Education as economic development strategy"
        ],
        "curriculum": {
            "Primary": "English, mother tongue, mathematics, science, social studies, moral education",
            "Secondary": "Express, Normal Academic, Normal Technical streams",
            "Post-secondary": "Junior College, Polytechnic, ITE (vocational)"
        },
        "teaching_methods": [
            "Direct instruction with high expectations",
            "Mastery learning before progression",
            "Extensive homework and supplementary classes",
            "Competition and ranking",
            "Recent shift: less streaming, more flexibility (2024 reforms)"
        ],
        "daily_schedule": {
            "Long school days": "8+ hours with co-curricular activities",
            "Supplementary classes": "After-school and weekend enrichment",
            "Intensive preparation": "For high-stakes examinations"
        },
        "outcomes": "Top PISA performance; 50% of global perfect IB scores (2020); economic miracle",
        "legacy": "Model for developing nations; debate: excellence vs. pressure",
        "literacy_rate": "97%+; bilingual proficiency high",
        "duration": "6 years primary; 4-5 years secondary; 2-3 years post-secondary"
    }
}

# Global education statistics
GLOBAL_STATS = {
    "Literacy Rates Historical": {
        "1800": {"World": 12, "Western Europe": 50, "North America": 60, "East Asia": 20, "South Asia": 10, "Sub-Saharan Africa": 5},
        "1900": {"World": 21, "Western Europe": 90, "North America": 90, "East Asia": 30, "South Asia": 10, "Sub-Saharan Africa": 5},
        "1950": {"World": 56, "Western Europe": 95, "North America": 95, "East Asia": 40, "South Asia": 18, "Sub-Saharan Africa": 10},
        "2000": {"World": 82, "Western Europe": 99, "North America": 99, "East Asia": 95, "South Asia": 60, "Sub-Saharan Africa": 60},
        "2024": {"World": 87, "Western Europe": 99, "North America": 99, "East Asia": 97, "South Asia": 75, "Sub-Saharan Africa": 67}
    },
    "School Enrollment": {
        "Primary": {"1950": 50, "1980": 80, "2000": 85, "2024": 90},
        "Secondary": {"1950": 20, "1980": 45, "2000": 65, "2024": 77},
        "Tertiary": {"1950": 3, "1980": 15, "2000": 25, "2024": 42}
    },
    "Education Expenditure % GDP": {
        "Global Average 2023": 3.51,
        "Highest": {"Kiribati": 14.2, "Namibia": 10.39, "Vanuatu": 10.11, "Sierra Leone": 9.44},
        "Major Economies": {"Sweden": 7.57, "Denmark": 7.0, "Norway": 6.96, "Finland": 6.54, "USA": 5.43, "UK": 5.9, "Germany": 5.45, "France": 5.43, "Japan": 3.34, "China": 3.99},
        "Lowest": {"Indonesia": 1.03, "Sri Lanka": 1.51, "Pakistan": 1.69, "Bangladesh": 1.83, "Nigeria": 0.38}
    },
    "Current Crisis 2024": {
        "Out of school (total)": 273000000,
        "Crisis-affected needing support": 234000000,
        "Out of school in crisis zones": 85000000,
        "Refugee children out of school": 48,
        "Refugees in university": 5,
        "Gender gap (millions more boys)": 7,
        "Learning poverty (primary)": 70,
        "Education share of humanitarian funding": 3
    }
}

# Famous educators data
EDUCATORS = [
    {
        "name": "Confucius (Kong Fuzi)",
        "period": "551-479 BCE",
        "location": "China",
        "contribution": "Founded private teaching; declared 'education for all without discrimination'; established model of teacher as moral guide",
        "methods": "Dialogue, personalized instruction, integration of moral and intellectual development",
        "legacy": "3,000 years of East Asian educational philosophy; world's most influential teacher",
        "students": "3,000+ disciples, including commoners like Yan Hui",
        "quote": "Education breeds confidence. Confidence breeds hope. Hope breeds peace."
    },
    {
        "name": "Socrates",
        "period": "470-399 BCE",
        "location": "Athens, Greece",
        "contribution": "Socratic method (elenchus); midwifery metaphor for teaching; pursuit of wisdom through questioning",
        "methods": "Dialectical questioning, intellectual midwifery, public dialogue in agora",
        "legacy": "Foundation of Western critical thinking; method still used in law and philosophy",
        "students": "Plato, Alcibiades, many Athenian youth",
        "quote": "I cannot teach anybody anything. I can only make them think."
    },
    {
        "name": "Plato",
        "period": "428/427-348/347 BCE",
        "location": "Athens, Greece",
        "contribution": "Founded Academy (387 BCE); theory of Forms; integration of mathematics and philosophy",
        "methods": "Socratic dialogue, mathematical training as spiritual preparation, research and publication",
        "legacy": "First institution of higher learning; 900 years of operation; Western philosophical canon",
        "students": "Aristotle, Lastheneia of Mantinea, Axiothea of Phlius",
        "quote": "The direction in which education starts a man will determine his future life."
    },
    {
        "name": "Aristotle",
        "period": "384-322 BCE",
        "location": "Macedonia/Athens",
        "contribution": "Founded Lyceum (335 BCE); empirical research methodology; comprehensive classification of knowledge",
        "methods": "Peripatetic lectures, systematic observation and collection, logical analysis",
        "legacy": "Scientific method foundation; organized knowledge into disciplines; tutored Alexander the Great",
        "students": "Alexander the Great, Theophrastus, many researchers",
        "quote": "Educating the mind without educating the heart is no education at all."
    },
    {
        "name": "Alcuin of York",
        "period": "735-804 CE",
        "location": "England/Frankish Empire",
        "contribution": "Architect of Carolingian Renaissance; standardized curriculum; developed Caroline minuscule script",
        "methods": "Dialogue format, question-and-answer, systematic grammar instruction",
        "legacy": "Preserved classical learning; established medieval educational standards; unified European scholarship",
        "students": "Charlemagne's court, cathedral school students across empire",
        "quote": "Man is the pupil of the angels, the companion of beasts, the mouthpiece of wisdom, the mirror of the divine."
    },
    {
        "name": "Vittorino da Feltre",
        "period": "1378-1446",
        "location": "Mantua, Italy",
        "contribution": "First humanist school (Casa Giocosa); holistic education integrating physical, intellectual, moral development",
        "methods": "Play-based learning for young children, individualized attention, sliding fee scale, physical education integrated",
        "legacy": "Renaissance educational model; educated nobility including Cecilia Gonzaga; humanist pedagogy",
        "students": "Gonzaga children, students from across Italy, poor talented students (free)",
        "quote": "We call our school a 'Pleasant House' because here learning is made joyful."
    },
    {
        "name": "Ignatius of Loyola",
        "period": "1491-1556",
        "location": "Spain/Global",
        "contribution": "Founded Society of Jesus (1540) for education; Ratio Studiorum (1599) standardized Jesuit education",
        "methods": "Rigorous curriculum progression, disputation, repetition, class competitions, teacher training",
        "legacy": "800+ colleges worldwide; most influential educational network in history; counter-reformation and global education",
        "students": "Elite Catholic youth globally, including converts in Asia and Americas",
        "quote": "Give me the child until he is seven and I will give you the man."
    },
    {
        "name": "John Amos Comenius",
        "period": "1592-1670",
        "location": "Moravia (Czech Republic)",
        "contribution": "Father of modern education; Orbis Pictus (first illustrated textbook); pansophism (universal knowledge)",
        "methods": "Sensory learning, illustrated texts, vernacular language instruction, graded curriculum",
        "legacy": "Influenced Rousseau, Pestalozzi, Froebel; universal education advocate; textbook innovation",
        "students": "Various across Europe, including Swedish schools",
        "quote": "We are all citizens of one world; we are all of one blood. To hate a man because he was born in another country is like hating oneself."
    },
    {
        "name": "Johann Heinrich Pestalozzi",
        "period": "1746-1827",
        "location": "Switzerland",
        "contribution": "Head, heart, and hands; education as natural development; emotional and moral education",
        "methods": "Object lessons, Anschauung (sense-perception), child-centered progression, loving atmosphere",
        "legacy": "Influenced Froebel, Montessori, progressive education; teacher training reform",
        "students": "Orphans at Stans, children at Yverdon institute",
        "quote": "Education is the natural, harmonious, and progressive development of the child's innate powers."
    },
    {
        "name": "Friedrich Fröbel",
        "period": "1782-1852",
        "location": "Germany",
        "contribution": "Founded kindergarten (1840); gifts and occupations; play as developmental necessity",
        "methods": "Structured play, geometric gifts (sphere, cylinder, cube), gardening, songs and movement",
        "legacy": "Kindergarten concept global; early childhood education as formal stage; child development stages",
        "students": "Young children at Blankenburg kindergarten",
        "quote": "Play is the highest expression of human development in childhood."
    },
    {
        "name": "Horace Mann",
        "period": "1796-1859",
        "location": "Massachusetts, USA",
        "contribution": "Father of American public education; 12 Annual Reports; Common School movement",
        "methods": "State oversight, teacher training (normal schools), standardized curriculum, moral education without sectarianism",
        "legacy": "American public school system; teacher professionalization; education as 'great equalizer'",
        "students": "Massachusetts school children, influence on national system",
        "quote": "Education, then, beyond all other devices of human origin, is the great equalizer of the conditions of men."
    },
    {
        "name": "John Dewey",
        "period": "1859-1952",
        "location": "USA",
        "contribution": "Progressive education; learning by doing; education as social reconstruction; Laboratory School",
        "methods": "Experiential learning, problem-solving, democratic classroom, integration of subjects through activities",
        "legacy": "Progressive education movement; project-based learning; influence on global education reform",
        "students": "Laboratory School students, generations of teachers and reformers",
        "quote": "Education is not preparation for life; education is life itself."
    },
    {
        "name": "Maria Montessori",
        "period": "1870-1952",
        "location": "Italy",
        "contribution": "Scientific pedagogy; prepared environment; auto-education; Casa dei Bambini (1907)",
        "methods": "Sensorial materials, mixed-age classrooms, 3-hour work cycles, teacher as observer/guide",
        "legacy": "Montessori method worldwide; early childhood revolution; respect for child autonomy",
        "students": "Rome's San Lorenzo district children, then global",
        "quote": "The greatest sign of success for a teacher is to be able to say, 'The children are now working as if I did not exist.'"
    },
    {
        "name": "Rudolf Steiner",
        "period": "1861-1925",
        "location": "Austria/Germany",
        "contribution": "Anthroposophical education; Waldorf School (1919); 7-year developmental cycles; eurythmy",
        "methods": "Main lesson blocks, delayed academics, arts integration, teacher looping (1-8), holistic development",
        "legacy": "1,000+ Waldorf schools globally; alternative education model; artistic and spiritual education",
        "students": "Waldorf-Astoria cigarette factory workers' children, then global",
        "quote": "Receive the children in reverence, educate them in love, and send them forth in freedom."
    },
    {
        "name": "Paulo Freire",
        "period": "1921-1997",
        "location": "Brazil",
        "contribution": "Critical pedagogy; Pedagogy of the Oppressed (1968); education for liberation; conscientization",
        "methods": "Dialogue, problem-posing education, praxis (reflection and action), literacy as political act",
        "legacy": "Critical pedagogy movement; adult literacy methods; education for social justice globally",
        "students": "Brazilian peasants, adult literacy learners worldwide",
        "quote": "Education either functions as an instrument to bring about conformity or freedom."
    },
    {
        "name": "Savitribai Phule",
        "period": "1831-1897",
        "location": "India",
        "contribution": "First female teacher in India; opened first school for girls (1848); fought caste and gender discrimination",
        "methods": "Direct instruction, community mobilization, training women teachers",
        "legacy": "Indian women's education movement; anti-caste education; symbol of educational equity",
        "students": "Lower-caste girls in Pune, Mahar community children",
        "quote": "We shall overcome, and success will be ours in the future. The future belongs to us."
    }
]

# ============================================
# HELPER FUNCTIONS
# ============================================

def create_timeline_figure():
    """Create interactive timeline visualization"""
    fig = go.Figure()
    
    periods = ["Ancient", "Medieval", "Early Modern", "Modern", "Contemporary"]
    colors = ["#DAA520", "#708090", "#4169E1", "#191970", "#00CED1"]
    years = [-3000, 500, 1500, 1800, 1945, 2030]
    
    for i, period in enumerate(periods):
        fig.add_trace(go.Scatter(
            x=[years[i], years[i+1]],
            y=[i*2, i*2], # Double spacing between era bars
            mode='lines',
            line=dict(color=colors[i], width=20),
            name=period,
            hoverinfo='name'
        ))
    
    # Add key events with aggressive staggering and line breaks to avoid all overlap
    events = [
        (-2600, "Edubba<br>established", 0, 0.6),
        (-387, "Plato's<br>Academy", 0, 0.6),
        (529, "Benedictine<br>schools", 1, 0.6),
        (1088, "University<br>of Bologna", 1, 1.4),
        (1378, "Vittorino's<br>Casa Giocosa", 2, 0.6),
        (1540, "Jesuit Order<br>founded", 2, 1.4),
        (1763, "Prussian<br>system", 3, 0.5),
        (1837, "Horace Mann's<br>reforms", 3, 1.2),
        (1896, "Dewey's Laboratory<br>School", 3, 1.8),
        (1907, "Montessori<br>method", 3, 0.5),
        (1919, "Waldorf<br>education", 3, 1.2),
        (1948, "Education as<br>human right", 4, 0.6),
        (2024, "AI education<br>revolution", 4, 1.4)
    ]
    
    for year, event, period_idx, y_offset in events:
        fig.add_trace(go.Scatter(
            x=[year],
            y=[period_idx * 2 + y_offset], # Use doubled index
            mode='markers+text',
            marker=dict(size=14, color=colors[period_idx], symbol='diamond', 
                        line=dict(width=1, color='white')),
            text=[event],
            textposition="top center",
            textfont=dict(size=8.5, color='white'),
            showlegend=False,
            hovertemplate=f"{year}: {event}<extra></extra>"
        ))
    
    fig.update_layout(
        title=dict(
            text="Education Systems Timeline: 5,000 Years of Learning",
            font=dict(size=24, family='Cinzel', color='#FFD700')
        ),
        xaxis=dict(
            title="Year",
            range=[-3500, 2050],
            zeroline=False,
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        yaxis=dict(
            showticklabels=False,
            range=[-1, 10], # Expanded range for doubled spacing
            gridcolor='rgba(255,255,255,0.1)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        showlegend=True,
        legend=dict(
            yanchor="top",
            y=0.9,
            xanchor="left",
            x=0.01,
            bgcolor='rgba(0,0,0,0.5)'
        ),
        height=700 # Increased slightly more
    )
    
    return fig

def create_literacy_chart():
    """Create literacy rate evolution chart"""
    years = [1800, 1900, 1950, 2000, 2024]
    regions = ["World", "Western Europe", "North America", "East Asia", "South Asia", "Sub-Saharan Africa"]
    
    fig = go.Figure()
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    for i, region in enumerate(regions):
        values = [GLOBAL_STATS["Literacy Rates Historical"][str(year)][region] for year in years]
        fig.add_trace(go.Scatter(
            x=years,
            y=values,
            mode='lines+markers',
            name=region,
            line=dict(width=3, color=colors[i]),
            marker=dict(size=8)
        ))
    
    fig.update_layout(
        title=dict(
            text="Global Literacy Evolution (1800-2024)",
            font=dict(size=20, family='Cinzel', color='#FFD700')
        ),
        xaxis=dict(
            title="Year",
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        yaxis=dict(
            title="Literacy Rate (%)",
            range=[0, 105],
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        legend=dict(
            bgcolor='rgba(0,0,0,0.5)',
            font=dict(color='white')
        ),
        height=500
    )
    
    return fig

def create_enrollment_chart():
    """Create school enrollment chart"""
    levels = ["Primary", "Secondary", "Tertiary"]
    years = [1950, 1980, 2000, 2024]
    
    data = []
    for level in levels:
        for year in years:
            data.append({
                "Level": level,
                "Year": year,
                "Rate": GLOBAL_STATS["School Enrollment"][level][str(year)]
            })
    
    df = pd.DataFrame(data)
    
    fig = px.bar(
        df,
        x="Year",
        y="Rate",
        color="Level",
        barmode="group",
        color_discrete_sequence=['#FFD700', '#FF6B6B', '#4ECDC4'],
        title="Global School Enrollment Rates by Level"
    )
    
    fig.update_layout(
        title_font=dict(size=20, family='Cinzel', color='#FFD700'),
        xaxis=dict(
            title="Year",
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        yaxis=dict(
            title="Enrollment Rate (%)",
            range=[0, 105],
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        legend=dict(
            bgcolor='rgba(0,0,0,0.5)',
            font=dict(color='white')
        ),
        height=450
    )
    
    return fig

def create_expenditure_chart():
    """Create education expenditure chart"""
    countries = ["Kiribati", "Namibia", "Sweden", "Denmark", "Finland", "USA", "UK", "Germany", "Japan", "China", "India", "Nigeria"]
    values = [14.2, 10.39, 7.57, 7.0, 6.54, 5.43, 5.9, 5.45, 3.34, 3.99, 4.64, 0.38]
    
    colors = ['#FF6B6B' if v > 10 else '#FFD700' if v > 5 else '#4ECDC4' if v > 3 else '#96CEB4' for v in values]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=countries,
        y=values,
        marker_color=colors,
        text=[f"{v}%" for v in values],
        textposition='outside',
        textfont=dict(color='white', size=10)
    ))
    
    fig.add_hline(y=3.51, line_dash="dash", line_color="white", 
                  annotation_text="Global Average (3.51%)", annotation_font_color="white")
    
    fig.update_layout(
        title=dict(
            text="Education Expenditure as % of GDP (2021-2023)",
            font=dict(size=20, family='Cinzel', color='#FFD700')
        ),
        xaxis=dict(
            tickangle=-45,
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        yaxis=dict(
            title="% of GDP",
            range=[0, 16],
            gridcolor='rgba(255,255,255,0.1)',
            tickfont=dict(color='white')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        showlegend=False,
        height=450
    )
    
    return fig

# ============================================
# MAIN APP
# ============================================

def main():
    # Sidebar navigation
    st.sidebar.markdown("""<div style='text-align: center; padding: 20px 0;'>
<h1 style='color: #FFD700; font-family: Cinzel;'>📚 EduHistory</h1>
<p style='color: #a8a8a8; font-style: italic;'>5,000 Years of Learning</p>
</div>""", unsafe_allow_html=True)
    
    page = st.sidebar.radio("Navigate", [
        "🏠 Home",
        "⏱️ Interactive Timeline",
        "🏛️ Ancient Civilizations",
        "⚔️ Medieval & Early Modern",
        "🌍 Modern Systems",
        "🚀 Future of Education",
        "👨‍🏫 Legendary Educators",
        "📊 Global Statistics",
        "🎓 Compare Systems"
    ])
    
    if page == "🏠 Home":
        show_home()
    elif page == "⏱️ Interactive Timeline":
        show_timeline()
    elif page == "🏛️ Ancient Civilizations":
        show_ancient()
    elif page == "⚔️ Medieval & Early Modern":
        show_medieval()
    elif page == "🌍 Modern Systems":
        show_modern()
    elif page == "🚀 Future of Education":
        show_future()
    elif page == "👨‍🏫 Legendary Educators":
        show_educators()
    elif page == "📊 Global Statistics":
        show_statistics()
    elif page == "🎓 Compare Systems":
        show_comparison()

def show_home():
    # Hero section
    st.markdown("""<div style='text-align: center; padding: 60px 20px; background: linear-gradient(135deg, rgba(102,126,234,0.2), rgba(118,75,162,0.2)); border-radius: 30px; margin-bottom: 40px;'>
<h1 style='font-size: 3.5rem; margin-bottom: 20px;'>The History of Education</h1>
<p class='subtitle' style='font-size: 1.5rem;'>From Sumerian Clay Tablets to AI-Powered Learning:<br>A Journey Through 5,000 Years of Human Knowledge Transmission</p>
</div>""", unsafe_allow_html=True)
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""<div class='metric-box'>
<div class='stat-highlight'>5,000+</div>
<div>Years of Formal Education</div>
</div>""", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""<div class='metric-box'>
<div class='stat-highlight'>273M</div>
<div>Children Out of School (2024)</div>
</div>""", unsafe_allow_html=True)
    
    with col3:
        st.markdown("""<div class='metric-box'>
<div class='stat-highlight'>87%</div>
<div>Global Adult Literacy Rate</div>
</div>""", unsafe_allow_html=True)
    
    with col4:
        st.markdown("""<div class='metric-box'>
<div class='stat-highlight'>$32B</div>
<div>AI Education Market by 2030</div>
</div>""", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Introduction
    st.markdown("""<div class='edu-card'>
<h2>🌍 The Greatest Human Endeavor</h2>
<p style='font-size: 1.1rem; line-height: 1.8;'>
Education is the most persistent and transformative human institution. From the scribes of ancient Sumer scratching cuneiform into wet clay, to AI tutors personalizing learning for millions, the transmission of knowledge has defined civilization itself.
</p>
<p style='font-size: 1.1rem; line-height: 1.8;'>
This comprehensive exploration traces education from its origins in <strong>3500 BCE Mesopotamia</strong> through the great civilizations of Egypt, China, India, Greece, Rome, the Islamic Golden Age, medieval Europe, and into the modern era of compulsory schooling, progressive reform, and AI revolution.
</p>
</div>""", unsafe_allow_html=True)
    
    # Featured sections
        # Featured sections
    st.markdown("### 🎯 Explore the Journey")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""<div class='edu-card' style='min-height: 420px;'>
<h3>🏛️ Ancient Foundations</h3>
<ul>
<li>Sumerian Edubba (3500 BCE)</li>
<li>Egyptian temple schools</li>
<li>Chinese Six Arts</li>
<li>Indian Gurukuls & Nalanda</li>
<li>Greek Academy & Lyceum</li>
</ul>
<p><em>Where writing, mathematics, and philosophy first became formal disciplines</em></p>
</div>""", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""<div class='edu-card' style='min-height: 420px;'>
<h3>⚔️ Medieval to Modern</h3>
<ul>
<li>Monastic preservation of knowledge</li>
<li>First universities (Bologna, Paris)</li>
<li>Renaissance humanism</li>
<li>Prussian compulsory system</li>
<li>Progressive education movement</li>
</ul>
<p><em>The evolution from elite clerical education to mass schooling</em></p>
</div>""", unsafe_allow_html=True)
    
    with col3:
        st.markdown("""<div class='edu-card' style='min-height: 420px;'>
<h3>🚀 Contemporary & Future</h3>
<ul>
<li>Finnish equity model</li>
<li>Singaporean meritocracy</li>
<li>AI-powered personalization</li>
<li>Global education crisis</li>
<li>2030-2050 projections</li>
</ul>
<p><em>Where technology, equity, and human flourishing converge</em></p>
</div>""", unsafe_allow_html=True)
    
    # Quote section
    st.markdown("""<div class='quote-block'>
"Education is the most powerful weapon which you can use to change the world."
<br><span style='font-size: 0.9rem; color: #FFD700;'>— Nelson Mandela</span>
</div>""", unsafe_allow_html=True)
    
    # Quick stats
    st.markdown("### 📈 Quick Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("First School", "Edubba, 2600 BCE", "Sumer")
    with col2:
        st.metric("First University", "Nalanda, 5th c. CE", "10,000 students")
    with col3:
        st.metric("Compulsory Education", "Prussia, 1763", "Global model")
    with col4:
        st.metric("AI Adoption", "86%", "College students, 2024")
    
    # Footer
    st.markdown("---")
    st.markdown("""<div style='text-align: center; color: #888; padding: 20px;'>
<p>Created with 📚 and 💻 | Data sourced from UNESCO, World Bank, academic research, and historical records</p>
<p>Explore the sidebar to begin your journey through 5,000 years of educational history</p>
</div>""", unsafe_allow_html=True)

def show_timeline():
    st.markdown("<h1>⏱️ Interactive Timeline: 5,000 Years of Education</h1>", unsafe_allow_html=True)
    
    # Timeline visualization
    fig = create_timeline_figure()
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Era selection
    era = st.selectbox("Select Era to Explore", list(TIMELINE_DATA.keys()))
    
    st.markdown(f"### {era}")
    
    # Display events in this era
    events = TIMELINE_DATA[era]
    
    for i, event in enumerate(events):
        with st.expander(f"{event['year']}: {event['title']}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"""<div class='timeline-card'>
<h4>{event['title']}</h4>
<p><strong>Location:</strong> {event['location']}</p>
<p><strong>Event:</strong> {event['event']}</p>
<p><strong>Impact:</strong> {event['impact']}</p>
</div>""", unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""<div style='background: rgba(255,215,0,0.1); padding: 15px; border-radius: 10px;'>
<p><strong>Students:</strong> {event['students']}</p>
<p><strong>Duration:</strong> {event['duration']}</p>
<p><strong>Key Subjects:</strong> {event['key_subjects']}</p>
</div>""", unsafe_allow_html=True)
    
    # Era summary
    st.markdown("---")
    st.markdown(f"### 📊 {era} Summary")
    
    if "Ancient" in era:
        st.markdown("""<div class='ancient-theme'>
<h4>Characteristics of Ancient Education</h4>
<ul>
<li><strong>Elite-only access:</strong> Literacy restricted to <1% of population</li>
<li><strong>Religious/Administrative purpose:</strong> Training priests and scribes</li>
<li><strong>Oral and written transmission:</strong> Memorization of sacred texts</li>
<li><strong>Physical discipline:</strong> Harsh punishment for errors</li>
<li><strong>Long duration:</strong> 7-20 years of training</li>
<li><strong>Gender exclusion:</strong> Almost exclusively male (rare exceptions)</li>
</ul>
</div>""", unsafe_allow_html=True)
    elif "Medieval" in era:
        st.markdown("""<div class='medieval-theme'>
<h4>Characteristics of Medieval Education</h4>
<ul>
<li><strong>Church dominance:</strong> Monasteries and cathedral schools preserve knowledge</li>
<li><strong>Seven Liberal Arts:</strong> Trivium (grammar, rhetoric, logic) and Quadrivium (arithmetic, geometry, music, astronomy)</li>
<li><strong>University corporations:</strong> First degree-granting institutions</li>
<li><strong>Latin universalism:</strong> Common language of scholarship across Europe</li>
<li><strong>Scholasticism:</strong> Integration of faith and reason through dialectic</li>
<li><strong>Manuscript culture:</strong> Hand-copying as primary knowledge preservation</li>
</ul>
</div>""", unsafe_allow_html=True)
    elif "Modern" in era:
        st.markdown("""<div class='modern-theme'>
<h4>Characteristics of Modern Education</h4>
<ul>
<li><strong>State control:</strong> National systems replace church dominance</li>
<li><strong>Compulsory attendance:</strong> Legal requirement for schooling</li>
<li><strong>Mass literacy:</strong> Expansion from elite to universal access</li>
<li><strong>Standardized curriculum:</strong> Common content for all students</li>
<li><strong>Teacher professionalization:</strong> Training institutions and certification</li>
<li><strong>Progressive alternatives:</strong> Child-centered, experiential learning</li>
</ul>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class='future-theme'>
<h4>Characteristics of Contemporary Education</h4>
<ul>
<li><strong>Human right:</strong> Universal declaration and global commitment</li>
<li><strong>Equity focus:</strong> Reducing gaps between demographics and regions</li>
<li><strong>Technology integration:</strong> From radio/TV to computers to AI</li>
<li><strong>Lifelong learning:</strong> Education extends beyond youth</li>
<li><strong>Global competition:</strong> PISA and international benchmarking</li>
<li><strong>AI revolution:</strong> Personalized, adaptive, ubiquitous learning</li>
</ul>
</div>""", unsafe_allow_html=True)

def show_ancient():
    st.markdown("<h1>🏛️ Ancient Civilizations: The Birth of Formal Education</h1>", unsafe_allow_html=True)
    
    # Civilization selector
    ancient_civs = ["Mesopotamia", "Ancient Egypt", "Ancient China", "Ancient India", "Ancient Greece", "Pre-Columbian Americas", "African Traditional"]
    selected = st.selectbox("Select Civilization", ancient_civs)
    
    data = CIVILIZATION_DATA[selected]
    
    # Header
    st.markdown(f"""<div class='ancient-theme' style='margin-bottom: 30px;'>
<h2>{selected}</h2>
<p style='font-size: 1.2rem;'><strong>Period:</strong> {data['period']} | <strong>System:</strong> {data['system_name']}</p>
</div>""", unsafe_allow_html=True)
    
    # Key features
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Key Features")
        for feature in data['key_features']:
            st.markdown(f"- {feature}")
    
    with col2:
        st.markdown("### 📚 Curriculum Structure")
        for level, content in data['curriculum'].items():
            st.markdown(f"**{level}:** {content}")
    
    # Teaching methods and schedule
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 👨‍🏫 Teaching Methods")
        for method in data['teaching_methods']:
            st.markdown(f"- {method}")
    
    with col2:
        st.markdown("### ⏰ Daily Schedule")
        for time, activity in data['daily_schedule'].items():
            st.markdown(f"**{time}:** {activity}")
    
    # Outcomes and legacy
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""<div class='info-box'>
<h4>🎓 Outcomes</h4>
<p>{data['outcomes']}</p>
</div>""", unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""<div class='success-box'>
<h4>🏛️ Legacy</h4>
<p>{data['legacy']}</p>
</div>""", unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""<div class='warning-box'>
<h4>📊 Statistics</h4>
<p><strong>Literacy Rate:</strong> {data['literacy_rate']}</p>
<p><strong>Duration:</strong> {data['duration']}</p>
</div>""", unsafe_allow_html=True)
    
    # Detailed information based on civilization
    st.markdown("---")
    st.markdown("### 🔍 Deep Dive")
    
    if selected == "Mesopotamia":
        st.markdown("""<div class='edu-card'>
<h4>The Edubba: World's First Schools</h4>
<p>The <strong>edubba</strong> (Sumerian: "House of Tablets") represents humanity's first formal educational institution. Established by <strong>2600 BCE</strong>, these temple-affiliated schools trained the scribal class that administered the complex urban civilizations of Sumer, Akkad, Babylon, and Assyria.</p>
<h5>The Scribal Curriculum</h5>
<p>Education followed a rigorous progression: students began with basic cuneiform signs, progressed through the <strong>Tetrad</strong> (four foundational compositions), then the <strong>Decad</strong> (ten advanced texts). Advanced training included mathematics (for surveying and construction), astronomy (for calendar-making), law (for contracts), and literature (including early versions of the <strong>Epic of Gilgamesh</strong>).</p>
<h5>Student Life</h5>
<p>The <em>Schooldays</em> text (c. 2000 BCE) provides a vivid first-person account: students woke before dawn, spent hours copying on clay tablets, and faced severe physical punishment for errors. The word for "teach" (<em>seba</em>) also meant "beat." Yet scribal graduates gained immense prestige and power—literacy was synonymous with authority in bureaucratic Mesopotamia.</p>
<h5>Technological Innovation</h5>
<p>Mesopotamian education produced remarkable achievements: the <strong>sexagesimal (base-60) number system</strong> (origin of our 60-minute hour), advanced algebra and geometry, and astronomical observations accurate enough to predict eclipses. These were practical sciences serving temple and palace administration.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "Ancient Egypt":
        st.markdown("""<div class='edu-card'>
<h4>The Per-Ankh: Houses of Life</h4>
<p>Ancient Egyptian education operated through <strong>Per-Ankh</strong> (Houses of Life) attached to temples, creating a dual-track system: <strong>scribal schools</strong> for administrative training and <strong>priestly colleges</strong> for advanced religious and scientific study.</p>
<h5>The Hieroglyphic Challenge</h5>
<p>Students mastered three distinct scripts: <strong>hieroglyphics</strong> (formal pictorial for monuments), <strong>hieratic</strong> (cursive administrative), and later <strong>demotic</strong> (popular simplified). With over 700 signs, Egyptian writing was extraordinarily complex—yet scribes achieved rapid literacy through rigorous training starting at age 5.</p>
<h5>Medical and Astronomical Excellence</h5>
<p>Egyptian priestly education included sophisticated <strong>medicine</strong> (the Edwin Smith Papyrus shows advanced surgical understanding) and <strong>astronomy</strong> (the 365-day calendar, more accurate than Europe's Julian calendar until the Gregorian reform). These were not merely theoretical but practical skills serving the pharaoh's court.</p>
<h5>Social Mobility Exception</h5>
<p>While generally hereditary and elite, Egyptian scribal education offered rare <strong>upward mobility</strong> during the Middle Kingdom (c. 1980-1630 BCE) when scribe shortages allowed talented commoners entry. The maxim "Be a scribe... put it in your heart that your hand is a protection for you" reflects the profession's desirability—exemption from taxes and manual labor.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "Ancient China":
        st.markdown("""<div class='edu-card'>
<h4>The Six Arts and the Scholar-Official</h4>
<p>The <strong>Liù Yì</strong> (六藝, Six Arts) established the world's longest-lasting educational framework, originating in the early <strong>Zhou Dynasty (1046 BCE)</strong> and continuing—with the Imperial Examination System—until <strong>1905 CE</strong>: a span of <strong>3,000 years</strong>.</p>
<h5>The Six Arts: Holistic Cultivation</h5>
<table class='styled-table'>
<tr><th>Art</th><th>Content</th><th>Purpose</th></tr>
<tr><td>Rites (禮)</td><td>Ceremonial protocols, etiquette, sacrifice</td><td>Moral cultivation, social hierarchy</td></tr>
<tr><td>Music (樂)</td><td>Instrumental, vocal, dance, poetry</td><td>Emotional harmony, aesthetic refinement</td></tr>
<tr><td>Archery (射)</td><td>Bow technique, ceremonial competition</td><td>Physical discipline, character testing</td></tr>
<tr><td>Charioteering (御)</td><td>Horse team management, vehicle control</td><td>Military skill, leadership under pressure</td></tr>
<tr><td>Calligraphy (書)</td><td>Character formation, classical transcription</td><td>Administrative literacy, cultural transmission</td></tr>
<tr><td>Mathematics (數)</td><td>Arithmetic, geometry, harmonics</td><td>Quantitative reasoning, practical management</td></tr>
</table>
<h5>Confucian Democratization</h5>
<p><strong>Confucius (551-479 BCE)</strong> revolutionized education by declaring <strong>"education for all without discrimination"</strong> (有教无类). While still limited by class in practice, Confucius accepted students based on dedication rather than birth—his most celebrated disciple, <strong>Yan Hui</strong>, was from humble origins.</p>
<h5>The Keju System: Meritocratic Examination</h5>
<p>Formalized in the <strong>Sui Dynasty (581 CE)</strong>, the <strong>keju</strong> (科举) examination system created a <strong>meritocratic civil service</strong> based on mastery of Confucian classics. By the <strong>Song Dynasty (960-1279)</strong>, it was the primary path to official position. The system unified China's vast territory through a common cultural elite—but emphasized rote memorization over creativity, leading to its abolition in <strong>1905</strong> as too inflexible for modernization.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "Ancient India":
        st.markdown("""<div class='edu-card'>
<h4>The Gurukul and the First Universities</h4>
<p>The <strong>gurukul</strong> system (from <strong>5000 BCE</strong>) represents one of humanity's most enduring educational models. Students (<em>shishya</em>) lived with teachers (<em>guru</em>) in residential communities (<em>ashrams</em>), creating total immersion in learning and character formation.</p>
<h5>The Upanayana: Sacred Initiation</h5>
<p>Entry into formal education occurred through the <strong>upanayana</strong> (sacred thread) ceremony at different ages by caste: <strong>Brahmins at 6</strong>, <strong>Kshatriyas at 8</strong>, <strong>Vaishyas at 11</strong>. This was not merely academic but spiritual rebirth—the student became "twice-born" (<em>dvija</em>).</p>
<h5>Nalanda: The World's First Residential University</h5>
<p>Founded in the <strong>5th century CE</strong>, <strong>Nalanda</strong> in Bihar, India, was the world's first residential university. At its peak, it hosted <strong>10,000 students</strong> and <strong>2,000 teachers</strong> from across Asia (China, Korea, Japan, Tibet). The library contained millions of manuscripts in three multi-story buildings. Admission required rigorous entrance examinations; students included the Chinese pilgrim <strong>Xuanzang</strong> (7th century).</p>
<h5>Comprehensive Curriculum</h5>
<p>Vedic education was remarkably broad: <strong>Four Vedas</strong> (sacred hymns), <strong>Six Vedangas</strong> (auxiliary disciplines including grammar, astronomy, ritual), <strong>Upanishads</strong> (philosophy), <strong>mathematics</strong> (including early algebra and number theory), <strong>medicine</strong> (<em>Ayurveda</em>), <strong>political science</strong> (<em>Arthashastra</em>), and <strong>yoga</strong> (physical and mental discipline). This was holistic education—intellectual, physical, spiritual, and practical.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "Ancient Greece":
        st.markdown("""<div class='edu-card'>
<h4>Paideia: The Cultivation of the Citizen</h4>
<p>Ancient Greek <strong>paideia</strong> (παιδεία) represents the foundation of <strong>Western educational philosophy</strong>. Unlike the utilitarian training of Mesopotamian scribes or the ritual focus of Egyptian priests, Greek education aimed at the <strong>holistic cultivation of the person</strong>—intellectual, physical, aesthetic, and moral—for democratic citizenship.</p>
<h5>Athenian Education: The Liberal Ideal</h5>
<p>Athenian education balanced <strong>gymnastics</strong> (physical training in wrestling, running, discus, javelin) with <strong>music</strong> (lyre, singing, poetry, which included all arts inspired by the Muses). This produced the <strong>kalos kagathos</strong>—the "beautiful and good" citizen capable of both war and wisdom.</p>
<h5>Plato's Academy: The First University</h5>
<p>Founded in <strong>387 BCE</strong> near Athens, the <strong>Academy</strong> was the first institution of higher learning. Plato's approach was revolutionary: <strong>mathematics as spiritual preparation</strong> for philosophy, <strong>Socratic dialogue</strong> rather than lecture, and <strong>research and publication</strong>. The Academy operated for <strong>900 years</strong>—until closed by Justinian I in 529 CE. Notably, it included female students: <strong>Lastheneia of Mantinea</strong> and <strong>Axiothea of Phlius</strong>.</p>
<h5>Aristotle's Lyceum: Empirical Research</h5>
<p>Founded in <strong>335 BCE</strong>, the <strong>Lyceum</strong> pioneered systematic research. Aristotle preferred <strong>lecturing while walking</strong> (peripatetic method) and established the first research library and museum. His students conducted empirical studies—Aristotle's biological research classified 500+ animal species. This was the origin of the <strong>scientific method</strong>.</p>
<h5>The Sophists and Professional Education</h5>
<p>The <strong>Sophists</strong> (5th century BCE) were professional teachers who traveled between city-states offering advanced instruction for fees. They taught <strong>rhetoric, grammar, ethics, and politics</strong>—the skills needed for democratic participation. Though criticized by Socrates and Plato for moral relativism, they democratized access to higher learning.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "Pre-Columbian Americas":
        st.markdown("""<div class='edu-card'>
<h4>Indigenous American Education: Calmecac and Yachaywasi</h4>
<p>Pre-Columbian civilizations developed sophisticated education systems independently of Old World influence. The <strong>Maya</strong>, <strong>Aztec</strong>, and <strong>Inca</strong> created distinct models reflecting their religious, military, and administrative needs.</p>
<h5>Maya: The Calmecac Temple Schools</h5>
<p>Maya education was conducted in <strong>calmecacs</strong> attached to temples. Reserved for <strong>nobility</strong>, training included <strong>hieroglyphic writing</strong> (one of only five independently developed writing systems), <strong>advanced mathematics</strong> (base-20 with concept of zero), <strong>astronomy</strong> (predicting eclipses, maintaining calendars more accurate than Europe's), and <strong>divination</strong>. Students endured severe self-discipline—abstinence, pain tolerance for bloodletting rituals, and group labor to build loyalty.</p>
<h5>Aztec: The Dual System</h5>
<p>The Aztecs maintained <strong>two distinct educational tracks</strong>: the <strong>calmecac</strong> for nobles (religion, history, writing, law, military leadership) and the <strong>telpochcalli</strong> for commoners (warfare, agriculture, craftsmanship). All young men aged 15+ attended the telpochcalli for military training. Additionally, the <strong>cuicacalli</strong> (House of Song) provided mandatory evening education for all children 12-15, teaching history and religion through memorized songs.</p>
<h5>Inca: The State-Controlled Yachaywasi</h5>
<p>The Inca Empire implemented the <strong>most centralized education system</strong> in the ancient world. At age 5, <strong>all children were taken from parents</strong> for state-supervised education in <strong>yachaywasi</strong> (houses of learning). Commoners received vocational training in collective agriculture and crafts; nobles underwent a rigorous <strong>four-year program</strong> at the <strong>Coricancha</strong> (Temple of the Sun) in Cuzco: Year 1 (Quechua), Year 2 (religion), Year 3 (<strong>quipu</strong>—knotted-string accounting), Year 4 (history, geometry, astronomy). The <strong>amautas</strong> (wise teachers) were encyclopedic scholars who trained the imperial elite.</p>
</div>""", unsafe_allow_html=True)
        
    elif selected == "African Traditional":
        st.markdown("""<div class='edu-card'>
<h4>Indigenous African Education: The Communal Paradigm</h4>
<p>Pre-colonial African education was <strong>fundamentally different</strong> from formal Western schooling, characterized by <strong>holism, functionality, and communal responsibility</strong>. There were no separate schools—education was integrated into daily life, with the entire community serving as teachers.</p>
<h5>Five Core Principles</h5>
<ul>
<li><strong>Preparationism:</strong> Education prepares for specific future societal roles</li>
<li><strong>Functionalism:</strong> Learning must serve practical community needs</li>
<li><strong>Perennialism:</strong> Transmission of eternal cultural values</li>
<li><strong>Communitarianism:</strong> Individual development serves collective welfare</li>
<li><strong>Holisticism:</strong> Integration of physical, moral, spiritual, intellectual development</li>
</ul>
<h5>Three-Tiered Structure</h5>
<p><strong>Family education (0-6 years):</strong> Mothers and extended family teach language, motor skills, social etiquette, and moral foundations through observation and participation.</p>
<p><strong>Community education (6-puberty):</strong> All adults teach through daily activities—boys learn herding/hunting in the fields, girls learn domestic arts at home. Oral literature (folktales, proverbs, epics) transmits history, ethics, and cultural identity.</p>
<p><strong>Initiation education (puberty-adulthood):</strong> Intensive rites of passage in "bush camps" or sacred groves. Physical ordeals test courage; elders transmit secret knowledge, sexual education, and adult responsibilities. This is <strong>formal education</strong> in indigenous African contexts—marked by ceremonial rebirth and community recognition.</p>
<h5>Oral Literature as Curriculum</h5>
<p>The <strong>griots</strong> (praise singers) and elders preserved genealogies, historical events, and moral lessons through <strong>epic poetry</strong>. Proverbs encapsulated wisdom ("The ruin of a nation begins in the homes of its people"). Riddles developed mental agility. This was not primitive but <strong>sophisticated pedagogy</strong> adapted to non-literate societies—memorization techniques allowed transmission of vast knowledge across generations.</p>
</div>""", unsafe_allow_html=True)

def show_medieval():
    st.markdown("<h1>⚔️ Medieval & Early Modern: From Monasteries to Mass Schooling</h1>", unsafe_allow_html=True)
    
    # Section selector
    section = st.selectbox("Select Period", [
        "Medieval Europe (500-1500)",
        "Islamic Golden Age (750-1258)",
        "Renaissance Humanism (1400-1600)",
        "Protestant Reformation & Literacy",
        "Early Modern State Systems"
    ])
    
    if section == "Medieval Europe (500-1500)":
        st.markdown("""
            <div class='medieval-theme' style='margin-bottom: 30px;'>
                <h2>Medieval European Education</h2>
                <p>From the fall of Rome to the Renaissance: Monastic preservation, cathedral schools, and the birth of universities</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""<div class='edu-card'>
<h4>🏛️ Monastic Schools (500-1200)</h4>
<p>After the fall of the Western Roman Empire (476 CE), <strong>Benedictine monasteries</strong> became the primary repositories of learning. St. Benedict's Rule (529 CE) established <strong>ora et labora</strong> (pray and work), with dedicated <strong>scriptoria</strong> for manuscript copying.</p>
<h5>The Seven Liberal Arts</h5>
<p>Medieval education codified the <strong>trivium</strong> (grammar, rhetoric, logic) and <strong>quadrivium</strong> (arithmetic, geometry, music, astronomy) as the foundation of all learning. This structure persisted for 800 years.</p>
<h5>Irish Monastic Renaissance</h5>
<p>Ireland, never conquered by Rome, developed unique centers like <strong>Clonmacnois</strong> ("university on the Shannon") and <strong>Iona</strong>. Irish monks preserved secular classics (Vergil, Cicero) and developed the <strong>Book of Kells</strong> and other masterpieces.</p>
</div>""", unsafe_allow_html=True)
        
        with col2:
            st.markdown("""<div class='edu-card'>
<h4>🎓 Rise of Universities (1100-1500)</h4>
<p>The transformation from cathedral schools to <strong>universities</strong> (corporations with legal autonomy) marked a pivotal shift:</p>
<ul>
<li><strong>Bologna (1088):</strong> Student-governed; law focus</li>
<li><strong>Paris (c. 1150):</strong> Master-governed; theological supremacy</li>
<li><strong>Oxford (1096), Cambridge (1209):</strong> Collegiate system</li>
</ul>
<h5>Scholasticism</h5>
<p>The medieval method integrated <strong>faith and reason</strong> through dialectic. Peter Abelard's <em>Sic et Non</em> (1120) presented contradictory theological authorities to train critical analysis. Thomas Aquinas's <em>Summa Theologica</em> (1265-1274) represented the synthesis.</p>
</div>""", unsafe_allow_html=True)
        
        # Carolingian Renaissance
        st.markdown("""
            <div class='edu-card'>
                <h4>📜 The Carolingian Renaissance (780-814)</h4>
                <p><strong>Charlemagne</strong> and <strong>Alcuin of York</strong> (735-804) established the 
                <strong>palace school</strong> and mandated schools in every monastery and cathedral. Alcuin's 
                <em>De Grammatica</em> standardized curriculum; his <strong>Caroline minuscule</strong> script improved 
                manuscript clarity. This laid groundwork for the 12th-century university explosion.</p>
            </div>
        """, unsafe_allow_html=True)
        
    elif section == "Islamic Golden Age (750-1258)":
        st.markdown("""
            <div style='background: linear-gradient(135deg, #006400, #228B22); color: white; padding: 20px; border-radius: 15px; margin-bottom: 30px;'>
                <h2>Islamic Golden Age Education</h2>
                <p>From Baghdad to Cordoba: Madrasas, the House of Wisdom, and the preservation of knowledge</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""<div class='edu-card'>
<h4>🏛️ The Madrasa System</h4>
<p>Islamic education developed <strong>formal colleges</strong> (<em>madrasas</em>) with endowed structures (<em>waqf</em>), faculty appointments, and structured curricula. The <strong>Al-Azhar</strong> (founded 970-972 in Cairo) became the world's second-oldest surviving degree-granting institution.</p>
<h5>Curriculum Structure</h5>
<ul>
<li><strong>Elementary (<em>kuttab</em>):</strong> Quran reading, Arabic grammar, basic arithmetic</li>
<li><strong>Madrasa:</strong> Islamic jurisprudence (<em>fiqh</em>), theology (<em>kalam</em>), Arabic language sciences, hadith, rhetoric</li>
<li><strong>Advanced:</strong> Philosophy (<em>falsafa</em>), medicine, mathematics, astronomy, optics, chemistry</li>
</ul>
<h4>🔬 The House of Wisdom (Bayt al-Hikma)</h4>
<p>Established in <strong>Baghdad</strong> under the Abbasid caliphs (8th-9th centuries), this was a major <strong>translation and research center</strong>. Scholars translated Greek, Persian, and Indian works into Arabic, preserving Aristotle, Galen, and Ptolemy while expanding their knowledge.</p>
<h5>Ijaza: The Personal Certification</h5>
<p>Islamic education used the <strong>ijaza</strong>—a personal license to teach specific texts—rather than institutional degrees. This created chains of authority (<em>isnad</em>) ensuring accurate transmission, particularly for religious texts.</p>
<h4>📚 Major Contributions</h4>
<p>Islamic education produced: <strong>algebra</strong> (al-Khwarizmi), <strong>algorithms</strong>, <strong>Arabic numerals</strong> (including zero), advances in <strong>optics</strong> (Ibn al-Haytham), <strong>medical canon</strong> (Ibn Sina/Avicenna), and preservation of Aristotelian philosophy that would fuel the European Renaissance.</p>
</div>""", unsafe_allow_html=True)
        
    elif section == "Renaissance Humanism (1400-1600)":
        st.markdown("""
            <div style='background: linear-gradient(135deg, #8B4513, #D2691E); color: #FFF8DC; padding: 20px; border-radius: 15px; margin-bottom: 30px;'>
                <h2>Renaissance Humanist Education</h2>
                <p>Rebirth of classical learning; the whole person; Vittorino da Feltre and the Casa Giocosa</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""<div class='edu-card'>
<h4>🏠 Vittorino da Feltre's Casa Giocosa (1423-1446)</h4>
<p>Vittorino established the <strong>"Pleasant House"</strong> in Mantua, Italy, creating the first <strong>humanist school</strong>. His approach was revolutionary:</p>
<h5>Holistic Development</h5>
<p>Vittorino educated <strong>"the complete citizen"</strong>—mind, body, and character. The curriculum included:</p>
<ul>
<li><strong>Classical languages:</strong> Latin and Greek through games for young children</li>
<li><strong>Mathematics:</strong> Games for beginners; drawing, mensuration, surveying for advanced</li>
<li><strong>Physical education:</strong> Riding, fencing, ball games, running—daily and compulsory "to correct self-indulgence and effeminacy"</li>
<li><strong>Music:</strong> Singing and instrumental performance integrated throughout</li>
<li><strong>Religion:</strong> Daily Mass, Divine Office, frequent confession—Vittorino's primary concern</li>
</ul>
<h5>Progressive Pedagogy</h5>
<p>Vittorino accepted only students he could teach responsibly; used a <strong>sliding fee scale</strong> (poor talented students admitted free); provided <strong>individual attention</strong>; and staged material incrementally to prevent frustration. He taught <strong>Cecilia Gonzaga</strong>, who by age 10 knew all Greek and Latin paradigms and was second only to her teacher in Greek in Mantua.</p>
<h4>📖 The Studia Humanitatis</h4>
<p>Renaissance education emphasized <strong>studia humanitatis</strong>: grammar, rhetoric, history, poetry, and moral philosophy. This was not merely academic but <strong>civic preparation</strong>—creating leaders for republics (and advice for princes, as Machiavelli demonstrated).</p>
</div>""", unsafe_allow_html=True)

        
    elif section == "Protestant Reformation & Literacy":
        st.markdown("""<div class='edu-card'>
<h4>📖 Literacy for Scripture: The Protestant Impetus</h4>
<p>The <strong>Protestant Reformation</strong> (1517 onward) fundamentally changed education by making <strong>individual Bible reading</strong> a religious imperative. Martin Luther insisted that every Christian should read Scripture, requiring universal literacy.</p>
<h5>Luther's Educational Reforms (1524)</h5>
<p>Luther's <em>To the Councilmen of All Cities in Germany</em> (1524) urged establishment of <strong>Christian schools</strong> for boys and girls:</p>
<ul>
<li>Compulsory attendance</li>
<li>State/city funding</li>
<li>Vernacular instruction (not just Latin)</li>
<li>Religious education as foundation</li>
</ul>
<h4>🎓 Jesuit Education: The Ratio Studiorum (1599)</h4>
<p>The <strong>Society of Jesus</strong> (founded 1540) created the most influential educational network in history. The <strong>Ratio Studiorum</strong> (1599) standardized curriculum across 800+ colleges:</p>
<h5>Structured Progression</h5>
<table class='styled-table'>
<tr><th>Stage</th><th>Duration</th><th>Content</th></tr>
<tr><td>Grammar</td><td>3 years</td><td>Latin, Greek, classical authors</td></tr>
<tr><td>Humanities</td><td>2 years</td><td>Rhetoric, poetry, history</td></tr>
<tr><td>Rhetoric</td><td>1 year</td><td>Cicero, Aristotle's Rhetoric</td></tr>
<tr><td>Philosophy</td><td>3 years</td><td>Logic, natural philosophy, ethics, mathematics</td></tr>
<tr><td>Theology</td><td>4 years</td><td>Thomas Aquinas, Scripture, controversial theology</td></tr>
</table>
<h5>Pedagogical Innovations</h5>
<p>Jesuit education introduced: <strong>class competitions</strong> (premios), <strong>disputation</strong> (structured debate), <strong>repetition</strong> (daily review), <strong>teacher training</strong> (3-year regency before theology), and <strong>missionary adaptation</strong> (learning local languages, accommodating cultures while maintaining doctrine).</p>
</div>""", unsafe_allow_html=True)

        
    else:  # Early Modern State Systems
        st.markdown("""<div class='modern-theme' style='margin-bottom: 30px;'>
<h2>Early Modern State Education Systems</h2>
<p>Prussia, France, and the birth of national compulsory schooling</p>
</div>""", unsafe_allow_html=True)
        st.markdown("""<div class='edu-card'>
<h4>⚔️ Prussia: The First Modern System (1763)</h4>
<p>The <strong>General School Regulation of 1763</strong> established the world's first <strong>national, compulsory, tax-funded education system</strong>:</p>
<h5>Revolutionary Features</h5>
<ul>
<li><strong>Universal compulsory education:</strong> All children, girls and boys, ages 5-13/14</li>
<li><strong>Municipality-funded:</strong> Local taxation supporting schools</li>
<li><strong>Standardized curriculum:</strong> Reading, writing, arithmetic, religion, music, duty</li>
<li><strong>Teacher professionalization:</strong> Johann Julius Hecker founded first teacher's seminary (1748); state certification required by 1810</li>
<li><strong>Military influence:</strong> System designed partly to create soldiers capable of analysis and decision-making; emphasis on order, discipline, nationalism</li>
</ul>
<h5>Three-Tier Structure</h5>
<table class='styled-table'>
<tr><th>Level</th><th>Purpose</th><th>Outcome</th></tr>
<tr><td>Volksschule</td><td>Primary education for masses</td><td>Basic literacy and numeracy</td></tr>
<tr><td>Realschule</td><td>Technical and commercial</td><td>Modern workforce</td></tr>
<tr><td>Gymnasium</td><td>Classical academic</td><td>University via Abitur examination</td></tr>
</table>
<h4>🇫🇷 French Centralization</h4>
<p>The <strong>Jules Ferry laws (1880s)</strong> established free, secular, compulsory education in France, creating a <strong>highly centralized national system</strong> with standardized curriculum still characteristic today. This was nation-building—creating unified French citizens from regional populations.</p>
</div>""", unsafe_allow_html=True)

def show_modern():
    st.markdown("<h1>🌍 Modern Education Systems: Compulsory, Progressive, and Global</h1>", unsafe_allow_html=True)
    
    # System selector
    system = st.selectbox("Select System", [
        "Horace Mann & American Common Schools",
        "British Colonial Education (India)",
        "Meiji Japan: Rapid Modernization",
        "Progressive Education (Dewey, Montessori)",
        "Alternative Models (Waldorf, etc.)",
        "Post-War Expansion & Democratization"
    ])
    
    if system == "Horace Mann & American Common Schools":
        st.markdown("""<div class='modern-theme' style='margin-bottom: 30px;'>
<h2>Horace Mann and the American Common School</h2>
<p>1837-1848: Creating the "great equalizer" of American democracy</p>
</div>""", unsafe_allow_html=True)
        
        st.markdown("""<div class='edu-card'>
<h4>📜 The 12 Annual Reports (1837-1848)</h4>
<p>As <strong>Secretary of the Massachusetts Board of Education</strong>, Horace Mann transformed American education through systematic reform:</p>
<table class='styled-table'>
<tr><th>Report</th><th>Year</th><th>Key Contribution</th></tr>
<tr><td>I</td><td>1837</td><td>Common School concept: universal, free, state oversight</td></tr>
<tr><td>II</td><td>1838</td><td>First Normal School (Lexington, 1839): teacher training</td></tr>
<tr><td>III</td><td>1839</td><td>School libraries: reading as foundation of self-education</td></tr>
<tr><td>IV</td><td>1840</td><td>School building standards: light, ventilation, hygiene</td></tr>
<tr><td>V</td><td>1841</td><td>Non-sectarian religious instruction (controversial)</td></tr>
<tr><td>VI</td><td>1842</td><td>Object teaching: learning through direct experience</td></tr>
<tr><td>VII</td><td>1843</td><td>Prussian visit: adapted (not adopted) European models</td></tr>
<tr><td>VIII</td><td>1844</td><td>Opposition to corporal punishment: "the right way is the pleasant way"</td></tr>
<tr><td>IX</td><td>1845</td><td>Curriculum: 3 Rs plus geography, history, music, PE</td></tr>
<tr><td>X</td><td>1846</td><td>Taxation for education: investment in future citizenship</td></tr>
<tr><td>XI</td><td>1847</td><td>Normal School curriculum: subject + pedagogy + practice</td></tr>
<tr><td>XII</td><td>1848</td><td>Summary: education as foundation of republican government</td></tr>
</table>
<h5>Child-Centered Philosophy</h5>
<p>Mann embraced the <strong>"innocent child"</strong> image—post-Calvinist view of childhood as formative period requiring proper environmental conditions. He rejected harsh discipline, arguing for <strong>moral suasion</strong> and example. His goal was creating <strong>"conscientious, zealous, inquisitive" (and obedient)</strong> citizens for democratic participation.</p>
<div class='quote-block'>
"Education, then, beyond all other devices of human origin, is the great equalizer of the conditions of men—the balance-wheel of the social machinery."
<br><span style='font-size: 0.9rem; color: #FFD700;'>— Horace Mann, 1848</span>
</div>
</div>""", unsafe_allow_html=True)

        
    elif system == "British Colonial Education (India)":
        st.markdown("""<div class='edu-card'>
<h4>🇮🇳 Macaulay's Minute on Education (February 2, 1835)</h4>
<p><strong>Thomas Babington Macaulay's</strong> decisive intervention established <strong>English education</strong> for colonial administration:</p>
<div class='quote-block'>
"I have no knowledge of either Sanscrit or Arabic... I am quite ready to take the Oriental learning at the valuation of the Orientalists themselves. I have never found one among them who could deny that a single shelf of a good European library was worth the whole native literature of India and Arabia."
</div>
<h5>The Anglicist Triumph</h5>
<table class='styled-table'>
<tr><th>Aspect</th><th>Pre-Macaulay (Orientalist)</th><th>Post-Macaulay (Anglicist)</th></tr>
<tr><td>Language</td><td>Sanskrit, Persian, Arabic, vernaculars</td><td>English (primary), limited vernacular</td></tr>
<tr><td>Literature</td><td>Classical Indian and Persian texts</td><td>English writers: Shakespeare, Bacon, Milton</td></tr>
<tr><td>History</td><td>Indian dynasties, Islamic chronicles</td><td>European history, British colonial "benefits"</td></tr>
<tr><td>Science</td><td>Ayurveda, Indian astronomy</td><td>Western experimental science</td></tr>
<tr><td>Purpose</td><td>Preserve indigenous knowledge</td><td>Create administrative class for British rule</td></tr>
</table>
<h4>📜 Wood's Dispatch (1854)</h4>
<p>The "Magna Carta of British Education in India" established:</p>
<ul>
<li>Department of Public Instruction in each province</li>
<li>Universities in Calcutta, Bombay, Madras (1857) as examining bodies</li>
<li>Grant-in-aid system for private schools meeting standards</li>
<li>Theoretical commitment to mass education (rarely implemented)</li>
</ul>
<h5>Social Consequences</h5>
<p>Macaulay's system created a <strong>"Brown Sahib"</strong> class—English-educated Indians alienated from masses and traditional culture. It produced clerks and administrators, not leaders. The devaluation of indigenous knowledge (Gurukuls, madrasas marginalized) created educational disruption that persists in debates about medium of instruction and curriculum content in post-colonial India.</p>
</div>""", unsafe_allow_html=True)
        
    elif system == "Meiji Japan: Rapid Modernization":
        st.markdown("""<div class='edu-card'>
<h4>🇯🇵 The Gakusei of 1872: Japan's Educational Revolution</h4>
<p>The <strong>Meiji Restoration (1868)</strong> overthrew the Tokugawa shogunate and initiated rapid modernization. Education was central to the project of <strong>"civilization and enlightenment"</strong> (bunmei kaika).</p>
<h5>The Fundamental Code of Education (Gakusei)</h5>
<p>Promulgated <strong>August 3, 1872</strong>, the Gakusei was revolutionary:</p>
<ul>
<li><strong>Universal compulsory education:</strong> All children, regardless of class</li>
<li><strong>Implementation by April 1873:</strong> Remarkably rapid execution</li>
<li><strong>Foreign teachers hired:</strong> "Oyatoi gaikokujin" from Europe and America</li>
<li><strong>Japanese students sent abroad:</strong> To learn Western methods</li>
<li><strong>Grade structure:</strong> Two levels, each 8 forms (semesters) of 6 months</li>
<li><strong>Daily schedule:</strong> 5 hours per day, 30 hours per week</li>
</ul>
<h5>Curriculum Modernization</h5>
<table class='styled-table'>
<tr><th>Semester</th><th>Content</th></tr>
<tr><td>First (Lower)</td><td>Spelling, calligraphy, word pronunciation, arithmetic</td></tr>
<tr><td>First (Upper)</td><td>Oral instruction in morals, word recitation</td></tr>
<tr><td>Progressive</td><td>History, geography, science, advanced mathematics</td></tr>
</table>
<h5>Challenges and Adaptations</h5>
<p>The initial implementation faced problems: theory inappropriate for 1870s Japan, adult-level textbook translations too complex for children, physics and chemistry too advanced for elementary students. The Ministry of Education responded with <strong>1873 revisions</strong>: simplified curriculum, more gradual progression, Normal School leadership in textbook development, and teaching aids (pronunciation charts, geometric models).</p>
<h5>Results</h5>
<p>By <strong>1900</strong>, Japan achieved <strong>near-universal literacy</strong>—one of the highest rates globally. The system created a technically educated population for industrialization, national unity through standardized education, and educated conscripts for modern military. This was the foundation of Japan's emergence as a major power.</p>
</div>""", unsafe_allow_html=True)
        
    elif system == "Progressive Education (Dewey, Montessori)":
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""<div class='edu-card'>
<h4>🧪 John Dewey: Learning by Doing</h4>
<p><strong>John Dewey (1859-1952)</strong> established the <strong>University of Chicago Laboratory School in 1896</strong> to test progressive educational methods.</p>
<h5>Four Core Principles</h5>
<ol>
<li><strong>Learning by doing:</strong> Active engagement, not passive reception; present-moment immersion</li>
<li><strong>Discussion and democratic deliberation:</strong> Classroom as democratic community; preparation for citizenship</li>
<li><strong>Educating the whole child:</strong> Intellectual, social, emotional, ethical growth equally important</li>
<li><strong>School as social institution:</strong> Education as force for societal improvement</li>
</ol>
<h5>Methods</h5>
<ul>
<li>Mixed-age grouping</li>
<li>Flexible scheduling based on interest and need</li>
<li>Integrated subjects through projects (cooking teaches chemistry, math, social studies)</li>
<li>No standardized tests; evaluation through observation and portfolios</li>
</ul>
<div class='quote-block'>
"Education is not preparation for life; education is life itself."
</div>
</div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""<div class='edu-card'>
<h4>🧒 Maria Montessori: Scientific Pedagogy</h4>
<p><strong>Dr. Maria Montessori (1870-1952)</strong>, Italy's first female physician, developed her method through scientific observation at <strong>Casa dei Bambini (1907)</strong>.</p>
<h5>Core Principles</h5>
<ol>
<li><strong>The absorbent mind (0-6):</strong> Young children effortlessly absorb environment</li>
<li><strong>Prepared environment:</strong> Child-sized, ordered, beautiful; freedom within limits</li>
<li><strong>Auto-education:</strong> Self-directed activity; materials with built-in error control</li>
<li><strong>Teacher as observer:</strong> Adult prepares environment, guides minimally</li>
</ol>
<h5>Curriculum Areas</h5>
<ul>
<li><strong>Practical Life:</strong> Care of self, environment, grace and courtesy</li>
<li><strong>Sensorial:</strong> Materials refining sight, touch, hearing, smell, taste</li>
<li><strong>Mathematics:</strong> Golden beads, spindle boxes, concrete to abstract</li>
<li>Language: Sandpaper letters, movable alphabet, reading before writing</li>
<li>Cultural: Geography, history, zoology, botany, science, art, music</li>
</ul>
<div class='quote-block'>
"The greatest sign of success for a teacher is to be able to say, 'The children are now working as if I did not exist.'"
</div>
</div>""", unsafe_allow_html=True)
        
    elif system == "Alternative Models (Waldorf, etc.)":
        st.markdown("""<div class='edu-card'>
<h4>🌟 Rudolf Steiner: Waldorf Education (1919)</h4>
<p><strong>Rudolf Steiner (1861-1925)</strong> founded the first <strong>Waldorf School in Stuttgart, Germany (1919)</strong> for the children of Waldorf-Astoria cigarette factory workers.</p>
<h5>Anthroposophical Foundation</h5>
<p>Based on <strong>anthroposophy</strong> (spiritual science), Waldorf education views the human as threefold—thinking, feeling, willing—and education as supporting the development of these capacities through <strong>seven-year cycles</strong>.</p>
<h5>Seven-Year Developmental Stages</h5>
<table class='styled-table'>
<tr><th>Age</th><th>Focus</th><th>Learning Mode</th><th>Characteristics</th></tr>
<tr><td>0-7</td><td>Will (physical)</td><td>Play, imitation, rhythm</td><td>No formal instruction; practical activities</td></tr>
<tr><td>7-14</td><td>Feeling (emotional)</td><td>Artistic, narrative, imagination</td><td>Main lesson blocks; class teacher 1-8</td></tr>
<tr><td>14-21</td><td>Thinking (intellectual)</td><td>Conceptual, dialectical</td><td>Specialist teachers; independent thought</td></tr>
</table>
<h5>Key Features</h5>
<ul>
<li><strong>Main lesson blocks:</strong> 90-120 minute morning blocks on single subject for 3-4 weeks</li>
<li><strong>Main lesson books:</strong> Students create own textbooks through handwriting and illustration</li>
<li><strong>Teacher looping:</strong> Same teacher accompanies class 1st-8th grade</li>
<li><strong>Eurythmy:</strong> Steiner-developed movement art making speech and music visible</li>
<li><strong>Delayed academics:</strong> Reading and writing introduced gradually; no standardized tests until high school</li>
<li><strong>Arts integration:</strong> Music, painting, sculpture, drama throughout curriculum</li>
<li><strong>No textbooks:</strong> Until high school, students produce their own materials</li>
</ul>
<div class='quote-block'>
"Receive the children in reverence, educate them in love, and send them forth in freedom."
</div>
</div>""", unsafe_allow_html=True)
        
    else:  # Post-War Expansion
        st.markdown("""<div class='edu-card'>
<h4>🌐 Post-War Democratization (1945-Present)</h4>
<p>The post-WWII era saw massive expansion of education as both <strong>human right</strong> and <strong>economic necessity</strong>.</p>
<h5>Key Developments</h5>
<ul>
<li><strong>1948 Universal Declaration of Human Rights:</strong> Article 26 establishes education as fundamental right</li>
<li><strong>UNESCO (1945):</strong> International educational cooperation and standards</li>
<li><strong>GI Bill (1944):</strong> Democratized US higher education; 2.2 million veterans attended college by 1956</li>
<li><strong>Higher Education Act (1965):</strong> Federal student aid transforming US university access</li>
<li><strong>Massification:</strong> Expansion from elite to mass higher education in developed nations</li>
<li><strong>Decolonization:</strong> New nations establishing education systems; challenges of language, curriculum, access</li>
</ul>
<h4>📊 Contemporary Global Landscape (2024)</h4>
<table class='styled-table'>
<tr><th>Indicator</th><th>Value</th></tr>
<tr><td>Global youth literacy</td><td>93% (up from 91% in 2014)</td></tr>
<tr><td>Adult literacy</td><td>88%; 754 million adults illiterate (63% women)</td></tr>
<tr><td>Early childhood education</td><td>50% global participation; Sub-Saharan Africa 27%</td></tr>
<tr><td>Crisis-affected children out of school</td><td>85 million; 50% in 5 countries</td></tr>
<tr><td>Refugee children out of school</td><td>48%; only 5% in university</td></tr>
<tr><td>US public school students</td><td>49.6 million (K-12)</td></tr>
<tr><td>US high school graduation rate</td><td>87%</td></tr>
<tr><td>Global education expenditure</td><td>3.51% GDP average; Kiribati 14.2%, Nigeria 0.38%</td></tr>
</table>
</div>""", unsafe_allow_html=True)

def show_future():
    st.markdown("<h1>🚀 The Future of Education: 2025-2050</h1>", unsafe_allow_html=True)
    
    # Section selector
    future_section = st.selectbox("Select Future Topic", [
        "AI & Personalized Learning",
        "Hybrid & Remote Education",
        "Global Education Crisis",
        "Sustainability & Green Schools",
        "Skills for 2030-2050",
        "Vision 2050"
    ])
    
    if future_section == "AI & Personalized Learning":
        st.markdown("""<div class='future-theme' style='margin-bottom: 30px;'>
<h2>AI Education Revolution: The 2030 Transformation</h2>
<p>From one-size-fits-all to hyper-personalized learning</p>
</div>""", unsafe_allow_html=True)
        
        # Market growth metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("2024 Market", "$5.88B", "Current")
        with col2:
            st.metric("2030 Projection", "$32.27B", "+449% growth")
        with col3:
            st.metric("Student AI Adoption", "86%", "College students, 2024")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            future_ai_html = """<div class='edu-card'>
<h4>🤖 AI Capabilities by 2030</h4>
<h5>1. Adaptive Learning Systems</h5>
<ul>
<li>Real-time performance analysis</li>
<li>Dynamic content adjustment (difficulty, pace, style)</li>
<li>Predictive intervention before failure</li>
<li>Personalized learning pathways</li>
</ul>
<h5>2. AI-Powered Tutoring</h5>
<ul>
<li>Multilingual 24/7 assistance</li>
<li>Socratic dialogue (questioning, not answering)</li>
<li>Emotional intelligence: recognizing frustration, confusion</li>
<li>Custom GPTs for specific subjects</li>
</ul>
</div>"""
            st.markdown(future_ai_html, unsafe_allow_html=True)
        
        with col2:
            future_immersive_html = """<div class='edu-card'>
<h4>🥽 Immersive Technologies</h4>
<table class='styled-table'>
<tr><th>Technology</th><th>Application</th></tr>
<tr><td>Virtual Reality (VR)</td><td>Field trips to Ancient Rome, inside human body, Mars surface</td></tr>
<tr><td>Augmented Reality (AR)</td><td>3D molecules on desk, historical figures in locations</td></tr>
<tr><td>Mixed Reality (MR)</td><td>Collaborative design in shared virtual-physical space</td></tr>
<tr><td>Haptic Feedback</td><td>Feeling textures, resistance, weight of virtual objects</td></tr>
</table>
<h5>Assessment Revolution</h5>
<ul>
<li>Continuous evaluation (no high-stakes testing)</li>
<li>Competency-based credentials</li>
<li>AI portfolio analysis</li>
<li>End of Carnegie Unit (seat-time)</li>
</ul>
</div>"""
            st.markdown(future_immersive_html, unsafe_allow_html=True)
        
        future_onesize_html = """<div class='info-box'>
<h4>🎯 The End of "One-Size-Fits-All"</h4>
<p>By 2030, the industrial model (same content, pace, method for all) will be replaced by:</p>
<ul>
<li><strong>Hyper-personalization:</strong> Curriculum tailored to individual learning style, pace, interests, career goals</li>
<li><strong>Student agency:</strong> Learners co-design educational pathways with AI guidance</li>
<li><strong>Mastery-based progression:</strong> Advancement upon competence, not age or time</li>
<li><strong>Lifelong integration:</strong> Education no longer confined to youth; continuous upskilling</li>
</ul>
</div>"""
        st.markdown(future_onesize_html, unsafe_allow_html=True)
        
    elif future_section == "Hybrid & Remote Education":
        future_hybrid_html = """<div class='edu-card'>
<h4>🌐 The Hybrid Learning Revolution</h4>
<p>COVID-19 accelerated transformation; by 2030, hybrid models are the new normal.</p>
<h5>From Traditional to 2030 Hybrid</h5>
<table class='styled-table'>
<tr><th>Element</th><th>Traditional</th><th>2030 Hybrid</th></tr>
<tr><td>Location</td><td>Fixed physical classroom</td><td>Anywhere with connectivity</td></tr>
<tr><td>Time</td><td>Synchronous, scheduled</td><td>Asynchronous + live sessions</td></tr>
<tr><td>Content delivery</td><td>Teacher lecture</td><td>AI tutors, VR, peer collaboration</td></tr>
<tr><td>Assessment</td><td>Exams, papers</td><td>Continuous, project-based</td></tr>
<tr><td>Credentials</td><td>Degrees, diplomas</td><td>Micro-credentials, skill badges</td></tr>
<tr><td>Duration</td><td>12-16 years in youth</td><td>Lifelong, intermittent</td></tr>
</table>
<h5>Cloud-Based Infrastructure</h5>
<ul>
<li>Universal access: Learning materials anytime, anywhere globally</li>
<li>Collaborative platforms: Students worldwide on shared projects</li>
<li>Digital materials: Interactive, updatable content replacing textbooks</li>
<li>Global classrooms: Cross-cultural peer learning as standard</li>
</ul>
</div>"""
        st.markdown(future_hybrid_html, unsafe_allow_html=True)
        
    elif future_section == "Global Education Crisis":
        future_crisis_header = """<div class='warning-box' style='margin-bottom: 30px;'>
<h2>⚠️ Global Education Crisis 2024</h2>
<p>The stark dichotomy between technological promise and ongoing crisis</p>
</div>"""
        st.markdown(future_crisis_header, unsafe_allow_html=True)
        # Crisis statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Out of School", "273 Million", "Children & youth globally")
        with col2:
            st.metric("Crisis-Affected", "234 Million", "Need urgent support")
        with col3:
            st.metric("In Crisis Zones", "85 Million", "37% of affected children")
        st.markdown("---")
        future_crisis_stats_html = """<div class='edu-card'>
<h4>📊 Crisis Statistics (2024)</h4>
<table class='styled-table'>
<tr><th>Indicator</th><th>Value</th><th>Notes</th></tr>
<tr><td>Total out of school</td><td>273 million</td><td>79M primary, 64M lower secondary</td></tr>
<tr><td>Crisis-affected needing support</td><td>234 million</td><td>+35M over 3 years</td></tr>
<tr><td>Out of school in crisis zones</td><td>85 million</td><td>50% in 5 countries</td></tr>
<tr><td>Refugee children out of school</td><td>48%</td><td>Only 5% in university</td></tr>
<tr><td>Gender gap (more boys)</td><td>7 million</td><td>140M boys vs 133M girls</td></tr>
<tr><td>Learning poverty (primary)</td><td>70%</td><td>Crisis-affected children</td></tr>
<tr><td>Education % of humanitarian funding</td><td>3%</td><td>Severely underfunded</td></tr>
</table>
<h4>🌍 Regional Disparities</h4>
<ul>
<li><strong>Sub-Saharan Africa:</strong> Hardest hit; school-age population grew 80% since 2000 but education expansion hasn't kept pace</li>
<li><strong>Low-income countries:</strong> 36% out-of-school rate vs 3% in high-income countries</li>
<li><strong>Sudan:</strong> 75% of school-aged children out of school (11 million children)</li>
<li><strong>Climate impact:</strong> 1 billion children at extremely high risk; 50 million had learning disrupted by climate hazards in East Asia and Pacific (2024)</li>
</ul>
<div class='quote-block'>
"Education is at a critical juncture. We are not on track to achieve SDG 4 by 2030. We must act now with urgency and scale."
<br><span style='font-size: 0.9rem; color: #FFD700;'>— UNESCO, 2024</span>
</div>
</div>"""
        st.markdown(future_crisis_stats_html, unsafe_allow_html=True)
        
    elif future_section == "Sustainability & Green Schools":
        future_green_html = """<div class='edu-card'>
<h4>🏫 The Green Schools Movement</h4>
<p>By 2030, sustainability will be integrated throughout education operations and curriculum.</p>
<h5>Green Campus Operations</h5>
<ul>
<li><strong>Net-zero schools:</strong> Carbon-neutral buildings with renewable energy, sustainable materials</li>
<li><strong>Circular economy practices:</strong> Zero-waste operations, food gardens, water recycling</li>
<li><strong>Biodiversity integration:</strong> School grounds as ecological learning laboratories</li>
<li><strong>Sustainable transportation:</strong> Electric buses, bike programs, car-free zones</li>
</ul>
<h5>Curriculum Integration</h5>
<table class='styled-table'>
<tr><th>Area</th><th>Integration</th></tr>
<tr><td>Climate literacy</td><td>Understanding climate systems, impacts, mitigation, adaptation</td></tr>
<tr><td>Systems thinking</td><td>Interconnectedness of environmental, social, economic systems</td></tr>
<tr><td>Regenerative practices</td><td>Beyond "do no harm" to active ecological restoration</td></tr>
<tr><td>Student agency</td><td>Youth-led sustainability projects, environmental advocacy</td></tr>
<tr><td>Indigenous knowledge</td><td>Traditional ecological wisdom integrated with science</td></tr>
</table>
<h5>Impact Evidence</h5>
<ul>
<li>Students with environment-based education reduce <strong>home energy consumption by 15%</strong> and <strong>school consumption by 30%</strong></li>
<li>Each additional year of girls' schooling substantially improves country's <strong>resilience to climate disasters</strong></li>
<li>Education sector: <strong>$4 billion annual losses</strong> from tropical cyclones alone—driving investment in resilient infrastructure</li>
</ul>
</div>"""
        st.markdown(future_green_html, unsafe_allow_html=True)
        
    elif future_section == "Skills for 2030-2050":
        future_skills_html = """<div class='edu-card'>
<h4>🎯 Future-Ready Skills: The Great Shift</h4>
<p>By 2030, automation and AI will eliminate many current jobs while creating new categories of work. Education systems are pivoting to emphasize human capabilities that technology cannot replicate.</p>
<h5>The Skills Shift</h5>
<table class='styled-table'>
<tr><th>Declining Emphasis</th><th>Growing Emphasis</th></tr>
<tr><td>Rote memorization</td><td>Critical thinking and analysis</td></tr>
<tr><td>Routine calculation</td><td>Creative problem-solving</td></tr>
<tr><td>Information recall</td><td>Information evaluation and synthesis</td></tr>
<tr><td>Individual competition</td><td>Collaboration and teamwork</td></tr>
<tr><td>Technical skills alone</td><td>Emotional intelligence and empathy</td></tr>
<tr><td>Single-discipline expertise</td><td>Interdisciplinary thinking</td></tr>
<tr><td>Following instructions</td><td>Entrepreneurial initiative</td></tr>
</table>
<h5>New Core Competencies for 2030-2050</h5>
<div class='info-box'>
<ul>
<li><strong>Complex communication:</strong> Nuanced human interaction AI cannot replicate</li>
<li><strong>Design thinking:</strong> Human-centered problem solving</li>
<li><strong>Cultural agility:</strong> Working across diverse global contexts</li>
<li><strong>Ethical reasoning:</strong> Navigating moral dilemmas of AI, biotechnology, climate</li>
<li><strong>Resilience and adaptability:</strong> Managing rapid change and uncertainty</li>
<li><strong>Sustainability literacy:</strong> Understanding environmental systems and regenerative practices</li>
<li><strong>AI literacy:</strong> Understanding capabilities, limitations, and ethical use of AI</li>
<li><strong>Metacognition:</strong> Learning how to learn; self-directed skill acquisition</li>
</ul>
</div>
<h5>Workforce Disruption Data</h5>
<ul>
<li><strong>78% of businesses</strong> using AI by late 2024 (up from 55% in 2023)</li>
<li>Entry-level white-collar jobs at risk; up to <strong>50% elimination</strong> predicted in some sectors</li>
<li>Education must shift from "job training" to "adaptability and lifelong learning"</li>
</ul>
</div>"""
        st.markdown(future_skills_html, unsafe_allow_html=True)
        
    else:  # Vision 2050
        future_vision_header = """<div class='future-theme' style='margin-bottom: 30px;'>
<h2>🔮 Vision 2050: The Education Landscape</h2>
<p>Speculative but grounded projections for the mid-century</p>
</div>"""
        st.markdown(future_vision_header, unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            future_tech_html = """<div class='edu-card'>
<h4>🔬 Technological Integration</h4>
<ul>
<li><strong>Brain-computer interfaces:</strong> Direct neural learning (advancing but speculative)</li>
<li><strong>Full-immersion VR:</strong> Indistinguishable from physical reality for historical, scientific, cultural exploration</li>
<li><strong>AI co-teachers:</strong> Every learner with personalized AI companion from birth through adulthood</li>
<li><strong>Quantum computing literacy:</strong> Understanding and utilizing quantum systems</li>
<li><strong>Holographic classrooms:</strong> 3D teachers and environments anywhere</li>
</ul>
</div>"""
            st.markdown(future_tech_html, unsafe_allow_html=True)
        with col2:
            future_org_html = """<div class='edu-card'>
<h4>🏛️ Organizational Transformation</h4>
<ul>
<li><strong>Dissolution of traditional schools:</strong> Learning embedded throughout life, community, work</li>
<li><strong>Credential fragmentation:</strong> Degrees replaced by comprehensive skill portfolios</li>
<li><strong>Global citizenship education:</strong> Universal curriculum fostering planetary consciousness</li>
<li><strong>Indigenous knowledge revival:</strong> Integration of traditional wisdom with scientific knowledge</li>
<li><strong>Intergenerational learning:</strong> Older adults learning alongside youth; reverse mentoring normalized</li>
</ul>
</div>"""
            st.markdown(future_org_html, unsafe_allow_html=True)
        future_final_vision_html = """<div class='edu-card'>
<h4>⚖️ Equity and Access in 2050</h4>
<div class='success-box'>
<ul>
<li><strong>Universal basic education:</strong> Guaranteed to all humans as fundamental right</li>
<li><strong>AI tutors in every language:</strong> Preservation and revitalization of endangered languages</li>
<li><strong>Refugee and crisis education:</strong> Mobile, resilient, distance-independent learning systems</li>
<li><strong>Neurodiversity celebration:</strong> Education designed for full spectrum of human cognition</li>
<li><strong>Global minimum education standard:</strong> No matter where born, access to quality learning</li>
</ul>
</div>
<h4>🌟 Purpose and Philosophy</h4>
<div class='info-box'>
<ul>
<li><strong>From job training to human flourishing:</strong> Education for wisdom, happiness, meaning, not just employment</li>
<li><strong>Ecological embeddedness:</strong> Humans understanding themselves as part of nature</li>
<li><strong>Cosmic perspective:</strong> Education situated in understanding of universe and humanity's place in it</li>
<li><strong>Ethical AI citizenship:</strong> Preparation for sharing world with artificial intelligence</li>
<li><strong>Consciousness development:</strong> Education as evolution of human awareness</li>
</ul>
</div>
<div class='quote-block'>
"The illiterate of the 21st century will not be those who cannot read and write, but those who cannot learn, unlearn, and relearn."
<br><span style='font-size: 0.9rem; color: #FFD700;'>— Alvin Toffler</span>
</div>
</div>"""
        st.markdown(future_final_vision_html, unsafe_allow_html=True)

def show_educators():
    st.markdown("<h1>👨‍🏫 Legendary Educators: Architects of Learning</h1>", unsafe_allow_html=True)
    
    # Search/filter
    search = st.text_input("Search educators by name, period, or contribution")
    
    # Filter educators
    filtered = [e for e in EDUCATORS if search.lower() in json.dumps(e).lower()] if search else EDUCATORS
    
    # Display in grid
    cols = st.columns(3)
    
    for i, educator in enumerate(filtered):
        with cols[i % 3]:
            educator_card_html = f"""<div class='edu-card' style='height: 400px; overflow-y: auto;'>
<h4>{educator['name']}</h4>
<p style='color: #FFD700; font-size: 0.9rem;'>{educator['period']} | {educator['location']}</p>
<p><strong>Contribution:</strong> {educator['contribution']}</p>
<p><strong>Methods:</strong> {educator['methods']}</p>
<p><strong>Legacy:</strong> {educator['legacy']}</p>
<p style='font-size: 0.85rem;'><strong>Students:</strong> {educator['students']}</p>
<div style='margin-top: 15px; padding: 10px; background: rgba(255,215,0,0.1); border-radius: 8px; font-style: italic; font-size: 0.9rem;'>
"{educator['quote']}"
</div>
</div>"""
            st.markdown(educator_card_html, unsafe_allow_html=True)
    
    # Detailed profiles for selected educators
    st.markdown("---")
    st.markdown("### 📖 Detailed Profiles")
    
    selected_profile = st.selectbox("Select educator for detailed biography", [e['name'] for e in EDUCATORS])
    
    educator = next(e for e in EDUCATORS if e['name'] == selected_profile)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        educator_profile_box_html = f"""<div class='metric-box'>
<h3>{educator['name']}</h3>
<p>{educator['period']}</p>
<p>{educator['location']}</p>
</div>"""
        st.markdown(educator_profile_box_html, unsafe_allow_html=True)
    
    with col2:
        educator_detail_card_html = f"""<div class='edu-card'>
<h4>Major Contribution</h4>
<p>{educator['contribution']}</p>
<h4>Pedagogical Methods</h4>
<p>{educator['methods']}</p>
<h4>Historical Impact</h4>
<p>{educator['legacy']}</p>
<h4>Notable Students</h4>
<p>{educator['students']}</p>
<div class='quote-block'>
{educator['quote']}
</div>
</div>"""
        st.markdown(educator_detail_card_html, unsafe_allow_html=True)

def show_statistics():
    st.markdown("<h1>📊 Global Education Statistics</h1>", unsafe_allow_html=True)
    
    # Chart selector
    chart = st.selectbox("Select Visualization", [
        "Literacy Rate Evolution (1800-2024)",
        "School Enrollment by Level (1950-2024)",
        "Education Expenditure by Country",
        "Current Crisis Dashboard"
    ])
    
    if chart == "Literacy Rate Evolution (1800-2024)":
        fig = create_literacy_chart()
        st.plotly_chart(fig, use_container_width=True)
        stats_literacy_insights_html = """<div class='edu-card'>
<h4>📈 Key Insights</h4>
<ul>
<li><strong>1800:</strong> Global literacy ~12%; massive regional disparities (Western Europe 50%, Sub-Saharan Africa 5%)</li>
<li><strong>1900:</strong> Industrial nations achieve mass literacy; colonial world remains largely illiterate</li>
<li><strong>1950:</strong> Post-war expansion; decolonization drives education development in Asia and Africa</li>
<li><strong>2000:</strong> Digital revolution; near-universal literacy in developed world; major gains in developing regions</li>
<li><strong>2024:</strong> 87% global adult literacy; persistent gaps in Sub-Saharan Africa and conflict zones; 754 million adults still illiterate (63% women)</li>
</ul>
</div>"""
        st.markdown(stats_literacy_insights_html, unsafe_allow_html=True)
        
    elif chart == "School Enrollment by Level (1950-2024)":
        fig = create_enrollment_chart()
        st.plotly_chart(fig, use_container_width=True)
        stats_enrollment_html = """<div class='edu-card'>
<h4>🎓 Enrollment Expansion</h4>
<ul>
<li><strong>Primary education:</strong> From 50% (1950) to 90% (2024)—massive success in basic access</li>
<li><strong>Secondary education:</strong> From 20% to 77%—the new global standard, though quality varies</li>
<li><strong>Tertiary education:</strong> From 3% to 42%—elite to mass higher education in 70 years</li>
<li><strong>The next challenge:</strong> Quality, relevance, and equity in access to meaningful learning</li>
</ul>
</div>"""
        st.markdown(stats_enrollment_html, unsafe_allow_html=True)
        
    elif chart == "Education Expenditure by Country":
        fig = create_expenditure_chart()
        st.plotly_chart(fig, use_container_width=True)
        stats_investment_html = """<div class='edu-card'>
<h4>💰 Investment Patterns</h4>
<ul>
<li><strong>Global average:</strong> 3.51% of GDP (2021-2023)</li>
<li><strong>Highest investors:</strong> Small island nations (Kiribati 14.2%) and Nordic countries (Sweden 7.57%, Denmark 7.0%)</li>
<li><strong>Major economies:</strong> USA 5.43%, UK 5.9%, Germany 5.45%, Japan 3.34%, China 3.99%</li>
<li><strong>Critical underinvestment:</strong> Nigeria 0.38%, Indonesia 1.03%—correlates with educational outcomes</li>
<li><strong>Efficiency matters:</strong> Finland achieves top results with 6.54% (below US spending)</li>
</ul>
</div>"""
        st.markdown(stats_investment_html, unsafe_allow_html=True)
        
    else:  # Crisis Dashboard
        # Crisis metrics
        col1, col2, col3, col4 = st.columns(4)
        
        crisis_data = GLOBAL_STATS["Current Crisis 2024"]
        
        with col1:
            st.metric("Out of School", f"{crisis_data['Out of school (total)']:,}", "Global total")
        with col2:
            st.metric("Crisis-Affected", f"{crisis_data['Crisis-affected needing support']:,}", "Need support")
        with col3:
            st.metric("Refugee Out of School", f"{crisis_data['Refugee children out of school']}%", "48% of refugees")
        with col4:
            st.metric("Humanitarian Funding", f"{crisis_data['Education share of humanitarian funding']}%", "Only 3%")
        
        st.markdown("---")
        
        # Crisis visualization
        fig = go.Figure()
        
        categories = ['Out of School\n(Global)', 'Crisis-Affected\n(Need Support)', 'In Crisis Zones\n(Out of School)', 
                     'Refugees\n(Out of School %)', 'Learning Poverty\n(Crisis-Affected %)']
        values = [273, 234, 85, 48, 70]
        
        fig.add_trace(go.Bar(
            x=categories,
            y=values,
            marker_color=['#FF6B6B', '#FF8E53', '#FF6B6B', '#C44569', '#786FA6'],
            text=[f"{v}M" if v > 10 else f"{v}%" for v in values],
            textposition='outside',
            textfont=dict(color='white', size=12)
        ))
        
        fig.update_layout(
            title=dict(
                text="Global Education Crisis Indicators (2024)",
                font=dict(size=20, family='Cinzel', color='#FFD700')
            ),
            xaxis=dict(tickfont=dict(color='white')),
            yaxis=dict(title="Millions / Percent", tickfont=dict(color='white'), gridcolor='rgba(255,255,255,0.1)'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        stats_crisis_html = """<div class='warning-box'>
<h4>⚠️ Crisis Concentration</h4>
<p>50% of out-of-school crisis-affected children concentrated in just <strong>5 countries</strong>:</p>
<ol>
<li><strong>Afghanistan</strong> — Taliban restrictions on girls' education</li>
<li><strong>Democratic Republic of Congo</strong> — Conflict and displacement</li>
<li><strong>Ethiopia</strong> — Regional conflicts and drought</li>
<li><strong>Pakistan</strong> — Access and quality challenges</li>
<li><strong>Sudan</strong> — Active conflict, 75% out of school</li>
</ol>
<p><strong>Climate change:</strong> 1 billion children at extremely high risk; education sector faces $4 billion annual losses from tropical cyclones alone.</p>
</div>"""
        st.markdown(stats_crisis_html, unsafe_allow_html=True)

def show_comparison():
    st.markdown("<h1>🎓 Compare Education Systems</h1>", unsafe_allow_html=True)
    
    # System selector
    col1, col2 = st.columns(2)
    
    with col1:
        system1 = st.selectbox("Select First System", list(CIVILIZATION_DATA.keys()), index=0)
    with col2:
        system2 = st.selectbox("Select Second System", list(CIVILIZATION_DATA.keys()), index=1)
    
    if system1 == system2:
        st.warning("Please select two different systems to compare")
        return
    
    data1 = CIVILIZATION_DATA[system1]
    data2 = CIVILIZATION_DATA[system2]
    
    # Comparison table
    st.markdown("### Side-by-Side Comparison")
    
    comparison_data = {
        "Aspect": ["Period", "Location", "System Name", "Literacy Rate", "Duration", "Key Features", 
                   "Teaching Methods", "Outcomes", "Legacy"],
        system1: [data1['period'], data1['location'], data1['system_name'], data1['literacy_rate'], 
                 data1['duration'], "; ".join(data1['key_features'][:3]), 
                 "; ".join(data1['teaching_methods'][:3]), data1['outcomes'][:100]+"...", 
                 data1['legacy'][:100]+"..."],
        system2: [data2['period'], data2['location'], data2['system_name'], data2['literacy_rate'], 
                 data2['duration'], "; ".join(data2['key_features'][:3]), 
                 "; ".join(data2['teaching_methods'][:3]), data2['outcomes'][:100]+"...", 
                 data2['legacy'][:100]+"..."]
    }
    
    df_compare = pd.DataFrame(comparison_data)
    
    # Styled comparison
    st.markdown("""
        <style>
        .comparison-table td {
            vertical-align: top;
            padding: 15px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    for i, row in df_compare.iterrows():
        col1, col2, col3 = st.columns([1, 2, 2])
        with col1:
            st.markdown(f"**{row['Aspect']}**")
        with col2:
            st.markdown(f"<div style='background: rgba(255,107,107,0.1); padding: 10px; border-radius: 5px;'>{row[system1]}</div>", 
                       unsafe_allow_html=True)
        with col3:
            st.markdown(f"<div style='background: rgba(78,205,196,0.1); padding: 10px; border-radius: 5px;'>{row[system2]}</div>", 
                       unsafe_allow_html=True)
    
    # Similarities and differences
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""<div class='success-box'>
<h4>🔍 Similarities</h4>
<ul>
<li>Both systems aimed at <strong>social reproduction</strong>—training next generation for societal roles</li>
<li><strong>Elite control</strong> in early periods; gradual democratization over time</li>
<li><strong>Moral/ethical component</strong>—education never purely technical</li>
<li><strong>Oral and written methods</strong> combined (varying ratios)</li>
<li><strong>Physical discipline</strong> common (though degrees varied enormously)</li>
</ul>
</div>""", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""<div class='info-box'>
<h4>🔍 Key Differences</h4>
<ul>
<li><strong>Access:</strong> """ + f"{system1} ({data1['literacy_rate']}) vs {system2} ({data2['literacy_rate']})" + """</li>
<li><strong>Duration:</strong> """ + f"{data1['duration']} vs {data2['duration']}" + """</li>
<li><strong>Curriculum focus:</strong> Religious vs secular, theoretical vs practical, individual vs collective</li>
<li><strong>Teaching methods:</strong> Rote vs inquiry, authoritarian vs democratic</li>
<li><strong>Outcomes:</strong> Administrative class vs democratic citizens vs collective workers</li>
</ul>
</div>""", unsafe_allow_html=True)
    
    # Historical influence
    comparison_influence_html = """<div class='edu-card'>
<h4>🌍 Historical Influence and Transfer</h4>
<p>Education systems have always influenced each other across cultures:</p>
<ul>
<li><strong>Prussia → USA:</strong> Horace Mann adapted (not adopted) Prussian system in 1843</li>
<li><strong>Islamic Spain → Europe:</strong> Translations of Aristotle, algebra, medical texts through Toledo</li>
<li><strong>India → Asia:</strong> Nalanda model influenced Chinese, Korean, Japanese education</li>
<li><strong>China → East Asia:</strong> Confucian examination system adopted in Korea, Vietnam, Japan</li>
<li><strong>Finland → Global:</strong> Equity model now studied worldwide</li>
</ul>
<p>No system developed in isolation; all are hybrid products of historical encounter and adaptation.</p>
</div>"""
    st.markdown(comparison_influence_html, unsafe_allow_html=True)

# ============================================
# RUN MAIN
# ============================================

if __name__ == "__main__":
    main()