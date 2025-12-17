from transformers import pipeline

class AdvisorySummarizer:
    def __init__(self, model_name="sshleifer/distilbart-cnn-12-6"):
        """
        Initializes the summarization pipeline.
        Using distilbart-cnn-12-6 for faster inference on local machines.
        """
        print(f"Loading model: {model_name}...")
        self.summarizer = pipeline("summarization", model=model_name)
        print("Model loaded successfully.")

    def summarize(self, text, max_length=150, min_length=40):
        """
        Summarizes the input text.
        """
        # Truncate text if it's too long for the model (simple truncation for MVP)
        # Real-world: Chunking solution needed for very long documents
        if len(text) > 3000:
             text = text[:3000]
        
        try:
            summary_output = self.summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
            return summary_output[0]['summary_text']
        except Exception as e:
            return f"Error during summarization: {str(e)}"

# Singleton instance to avoid reloading model on every request if imported
_summarizer_instance = None

def get_summarizer():
    global _summarizer_instance
    if _summarizer_instance is None:
        _summarizer_instance = AdvisorySummarizer()
    return _summarizer_instance
