# 🎵 Transformer Music Generator 🎶

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![Deep Learning](https://img.shields.io/badge/Deep%20Learning-Transformer-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

A **Transformer-based deep learning application** that generates original piano music from MIDI time-series data.  
The project uses **self-attention (Multi-Head Attention)** and provides an **interactive Streamlit web interface** to train the model and play AI-generated music directly in the browser.

---

## 🚀 Key Highlights (Recruiter Section)

- ✔ Transformer (Self-Attention) based sequence modeling  
- ✔ End-to-end **Music Generation from MIDI data**  
- ✔ Interactive **Streamlit Web App**  
- ✔ Real-world dataset (MAESTRO – professional piano recordings)  
- ✔ CPU & GPU compatible (TensorFlow)  
- ✔ Clean, modular, resume-ready project  

---

## 🧠 Tech Stack

- **Programming Language:** Python  
- **Deep Learning:** TensorFlow / Keras  
- **Model Architecture:** Transformer (Multi-Head Attention)  
- **Data Processing:** music21  
- **Web Framework:** Streamlit  
- **Dataset:** MAESTRO MIDI Dataset  

---

## 🏗️ Project Architecture
transformer-music-generator/
│
├── app.py # Streamlit web app
├── requirements.txt # Dependencies
├── run_streamlit.bat # One-click Windows runner
├── .gitignore
│
├── data/
│ └── midi_songs/ # (User downloads dataset here)
│
└── output/
└── generated_music.mid

---

## 🎼 How It Works

1. Loads piano MIDI files from the MAESTRO dataset  
2. Converts musical notes into numerical sequences  
3. Trains a **Transformer model** using self-attention  
4. Generates new musical note sequences  
5. Converts predictions back into MIDI format  
6. Plays the generated music directly in the browser 🎧  

---

## ▶️ Demo (Screenshots)

### 🔹 Streamlit Web Interface
![Streamlit UI](screenshots/ui.png)

### 🔹 Music Generation Output
![Music Output](screenshots/output.png)

> 📌 *Screenshots are stored in the `/screenshots` folder.*

---

## ⚙️ Installation & Usage

### 1️⃣ Clone Repository
```bash
git clone https://github.com/rupalikale15/transformer-music-generator.git
cd transformer-music-generator
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Download Dataset
Download MAESTRO MIDI Dataset
👉 https://magenta.tensorflow.org/datasets/maestro
Extract and place MIDI files into:
data/midi_songs/
4️⃣ Run Application
streamlit run app.py
or (Windows one-click):run_streamlit.bat
📊 Dataset Information

Dataset Name: MAESTRO (v3.0.0)
Type: Piano MIDI recordings
Size: ~1,200 files
Source: Google Magenta Project
⭐ Future Enhancements
Style-based generation (Classical / Jazz / Pop)
Model checkpointing (no retrain every run)
Transformer with positional encoding
Cloud deployment (Streamlit Cloud / HuggingFace Spaces)

👤 Author
Rupali Kale
Aspiring Machine Learning Engineer | Data Science Enthusiast
🔗 GitHub: https://github.com/rupalikale1
