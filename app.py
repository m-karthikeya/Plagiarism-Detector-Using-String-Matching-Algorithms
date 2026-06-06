#app
import streamlit as st
import os
import time
import pandas as pd
import matplotlib.pyplot as plt
from src.detector import PlagiarismDetector

def save_uploaded_file(uploaded_file, filename: str) -> str:
    """
    Saves uploaded Streamlit files to the local directory for processing.
    """
    if not os.path.exists('documents'):
        os.makedirs('documents')
    filepath = os.path.join('documents', filename)
    with open(filepath, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return filepath

def generate_comparison_chart(results_df: pd.DataFrame) -> None:
    """
    Generates a matplotlib chart comparing algorithm execution times and saves 
    a high-resolution copy silently without rendering it in the UI.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    colors = ['#FF4B4B', '#0068C9', '#29B09D']
    bars = ax.bar(results_df['Algorithm'], results_df['Execution Time (ms)'], color=colors)
    
    ax.set_title('String Matching Algorithm Performance', fontsize=14, pad=15)
    ax.set_ylabel('Execution Time (milliseconds)', fontsize=11)
    ax.set_xlabel('Algorithm', fontsize=11)
    
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.3f} ms',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), 
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)

    if not os.path.exists('images'):
        os.makedirs('images')
    
    chart_path = os.path.join('images', 'algorithm_comparison_chart.png')
    fig.savefig(chart_path, dpi=300, bbox_inches='tight')
    plt.close(fig)

st.set_page_config(page_title="Plagiarism Engine", page_icon="🔍", layout="wide")
st.title("🔍 Plagiarism Detection Engine")
st.markdown("Benchmarking **Knuth-Morris-Pratt**, **Rabin-Karp**, and **Naive** string matching algorithms.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Original Source Document")
    source_file = st.file_uploader("Upload Source Text", type=['txt'], key="source")

with col2:
    st.subheader("📝 Submitted Document")
    suspect_file = st.file_uploader("Upload Document to Check", type=['txt'], key="suspect")

if st.button("Analyze Documents", type="primary"):
    if source_file and suspect_file:
        with st.spinner('Executing search algorithms and benchmarking performance...'):
            source_path = save_uploaded_file(source_file, "source.txt")
            suspect_path = save_uploaded_file(suspect_file, "suspect.txt")
            
            algorithms = ["Naive", "KMP", "Rabin-Karp"]
            performance_data = []
            final_score = 0.0
            final_matches = []
            
            for algo in algorithms:
                detector = PlagiarismDetector(algorithm=algo)
                
                start_time = time.perf_counter()
                results = detector.analyze(source_path, suspect_path)
                end_time = time.perf_counter()
                
                execution_time_ms = (end_time - start_time) * 1000
                
                performance_data.append({
                    "Algorithm": algo,
                    "Execution Time (ms)": execution_time_ms
                })
                
                final_score = results["score"]
                final_matches = results["matches"]

            st.divider()
            
            st.header("📊 Analytics Report")
            if final_score > 0:
                st.error(f"**Similarity Score:** {final_score:.2f}%")
                st.markdown("### 🚨 Matching Segments Detected:")
                for idx, match in enumerate(final_matches, 1):
                    st.warning(f"**{idx}.** \"{match}\"")
            else:
                st.success(f"**Similarity Score:** {final_score:.2f}% - No copied content detected!")
            
            st.divider()
            
            st.header("⚡ Performance Benchmark")
            df_results = pd.DataFrame(performance_data)
            
            # Display metrics natively instead of a chart
            metric_cols = st.columns(len(algorithms))
            for index, row in df_results.iterrows():
                with metric_cols[index]:
                    st.metric(label=f"{row['Algorithm']} Execution", value=f"{row['Execution Time (ms)']:.3f} ms")
            
            # Silently generate the social media asset
            generate_comparison_chart(df_results)

    else:
        st.warning("Please upload both text files to run the analysis.")