# Stock Forecasting Project

## Steps to Run

1. Create virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
3. cd src
   python preprocess.py
4. Run the main script:
   ```bash
   python main.py
5. cd app
   streamlit run app.py
6. Open your web browser and go to `http://localhost:8501` to view the Streamlit app.
