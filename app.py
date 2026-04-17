import streamlit as st

from agent import analyze_competitor


st.set_page_config(
    page_title="AI Competitive Intelligence Dashboard",
    page_icon="🕵️",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 1.5rem;
        }
        .report-card {
            background: linear-gradient(135deg, #f8fbff 0%, #eef5ff 100%);
            border: 1px solid #d6e4ff;
            border-radius: 14px;
            padding: 1.2rem 1.4rem;
            margin-top: 0.4rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🕵️ AI Competitive Intelligence Dashboard")
st.markdown("""
    **Get instant AI-powered competitor analysis.**  
    Enter any company name below and receive a professional business report (overview, SWOT, positioning, and actionable recommendations).
""")

with st.sidebar:
    st.header("⚙️ Configuration")
    industry = st.selectbox(
        "Industry / Sector",
        [
            "Technology",
            "Finance",
            "Retail",
            "Healthcare",
            "Automotive",
            "Consumer Goods",
            "Other",
        ],
    )
    num_insights = st.slider(
        "Number of Key Insights",
        min_value=3,
        max_value=8,
        value=5,
        help="How detailed should the recommendations be?",
    )

company_name = st.text_input(
    "Enter competitor company name:",
    placeholder="e.g. Tesla, Alibaba, JPMorgan, Nike",
    help="Type the exact company name you want to analyze",
)

analyze_clicked = st.button(
    "🔍 Analyze Competitor",
    type="primary",
    use_container_width=True,
)

if analyze_clicked:
    company_clean = company_name.strip()

    if not company_clean:
        st.error("⚠️ Please enter a company name!")
    else:
        
        with st.spinner("🤖 AI Agent is analyzing the competitor... Please wait"):
            try:
               
                result = analyze_competitor(
                    company=company_name.strip(),
                    industry=industry,
                    num_insights=num_insights
                )
                
              
                st.success("✅ Analysis completed successfully!")
                
                
                st.subheader(f"📊 Competitive Intelligence Report: {company_name}")
                st.markdown(result)   
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Tip: Make sure your `.env` file contains a valid Deepseek API key.")
