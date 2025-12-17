import streamlit as st
import utils
from model import get_summarizer
from extractor import get_extractor
from gtts import gTTS
import tempfile
import pandas as pd
import collections

# --- Page Config ---
st.set_page_config(
    page_title="AgroSmart Analysis",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom Dark-Friendly CSS ---
st.markdown("""
<style>
    /* Headers */
    h1, h2, h3 {
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Custom Navbar-like Header */
    .main-header {
        background: linear-gradient(90deg, #1b5e20 0%, #2e7d32 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.2rem;
        font-weight: 600;
    }
    
    /* Summary Box - Dark Mode Compatible */
    .summary-box {
        background-color: rgba(255, 255, 255, 0.05); /* Transparent white for overlay effect */
        color: inherit; /* Inherit text color from theme (white in dark mode) */
        font-size: 1.05rem;
        line-height: 1.6;
        padding: 25px;
        border-radius: 12px;
        border-left: 6px solid #4CAF50;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }

    /* Alerts */
    .alert-box {
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255,255,255,0.1);
    }
</style>
""", unsafe_allow_html=True)

# --- Header Section ---
st.markdown("""
<div class="main-header">
    <h1>🌾 AgroSmart Advisory</h1>
    <p>Advanced Crop Intelligence System</p>
</div>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/6063/6063234.png", width=70) 
    st.title("Control Panel")
    
    with st.expander("⚙️ Model Config", expanded=True):
        max_len = st.slider("Max Summary Length", 100, 500, 150)
        min_len = st.slider("Min Summary Length", 30, 200, 50)
    
    st.markdown("---")
    st.info("💡 **Pro Tip**: Use 'Audio Mode' to listen to advisories in the field.")

# --- Main Content ---
st.subheader("📁 Analysis Console")
uploaded_file = st.file_uploader("Upload Bulletin (PDF)", type="pdf")

if uploaded_file is not None:
    with st.spinner('🔄 Analyzing Bulletin via NLP Pipeline...'):
        text = utils.extract_text_from_pdf(uploaded_file)
        clean_text = utils.clean_text(text)
    
    if clean_text:
        # Layout: Tabs for cleaner UI
        tab1, tab2, tab3 = st.tabs(["📝 Summary & Insights", "📊 Data Analytics", "📄 Source Text"])
        
        # 1. GENERATE RESULTS ONCE
        summarizer = get_summarizer()
        summary = summarizer.summarize(clean_text, max_length=max_len, min_length=min_len)
        
        extractor = get_extractor()
        entities = extractor.extract_entities(clean_text)
        
        # --- TAB 1: Main Summary ---
        with tab1:
            st.subheader("Executive Summary")
            st.markdown(f"""
            <div class="summary-box">
                {summary}
            </div>
            """, unsafe_allow_html=True)
            
            # Action Buttons
            col_a, col_b = st.columns(2)
            with col_a:
                # Text to Speech
                if st.button("🔊 Listen to Advisory"):
                    try:
                        tts = gTTS(text=summary, lang='en')
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                            tts.save(fp.name)
                            st.audio(fp.name, format='audio/mp3')
                    except Exception as e:
                        st.error(f"Audio generation failed: {e}")
            
            with col_b:
                st.download_button("💾 Download Report", summary, file_name="advisory_summary.txt")

            # Entity Highlights
            if entities["chemicals"] or entities["crops"]:
                st.markdown("---")
                st.subheader("⚠️ Critical Alerts")
                c1, c2 = st.columns(2)
                with c1:
                    if entities["crops"]:
                        st.markdown("**🌾 Affected Crops**")
                        for crop in entities["crops"]:
                            st.markdown(f"- {crop}")
                with c2:
                    if entities["chemicals"]:
                        st.markdown("**💊 Recommended Chemicals**")
                        for chem in entities["chemicals"]:
                            st.markdown(f"- {chem}")

        # --- TAB 2: Graphs/Analytics ---
        with tab2:
            st.subheader("📊 Entity Frequency Analysis")
            st.caption("Visualizing the focus areas of the advisory bulletin.")
            
            # Simple Frequency Count of extracted entities in the text
            all_entities = entities["crops"] + entities["chemicals"]
            if all_entities:
                # Count occurances using regex for accuracy
                counts = {}
                for entity in all_entities:
                    counts[entity] = clean_text.lower().count(entity.lower())
                
                # Create DataFrame for Chart
                df = pd.DataFrame(list(counts.items()), columns=['Entity', 'Mentions'])
                df = df.sort_values(by='Mentions', ascending=False)
                
                # Bar Chart
                st.bar_chart(df.set_index('Entity'))
            else:
                st.info("No specific crop/chemical entities detected for visualization.")

        # --- TAB 3: Source ---
        with tab3:
            st.text_area("Full Extracted Text", clean_text, height=600)
            
    else:
        st.error("❌ Error: Could not extract text from the PDF.")
else:
    # Empty State
    st.info("👆 Please upload a PDF file to begin analysis.")
