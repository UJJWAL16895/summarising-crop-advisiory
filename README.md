# Crop Disease Advisory Summarizer 🌾

A Final Year NLP Project that summarizes agricultural bulletins using AI.

## 🚀 Setup Instructions

1.  **Open Terminal** in this folder.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: Pytorch (torch) might take a while to download.*

3.  **Run the App**:
    ```bash
    streamlit run src/app.py
    ```

## 📁 Project Structure
*   `src/app.py`: The Main Frontend (Streamlit).
*   `src/model.py`: The Brain (AI Model).
*   `src/utils.py`: Helper functions (PDF reading).
*   `data/`: Place your sample PDFs here.

## 🤖 Tech Stack
*   **Python 3.9+**
*   **Hugging Face Transformers** (BART Model)
*   **Streamlit** (UI)
*   **PDFPlumber** (PDF Extraction)
