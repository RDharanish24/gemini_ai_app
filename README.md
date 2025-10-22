# 🤖 Gemini AI Streamlit App

An interactive **Streamlit web application** powered by **Google’s Gemini API** that performs multiple AI tasks like chatting, image captioning, text embeddings, and answering questions — all in one place.

---
## 📸 Screenshot

![App Screenshot](IMAGES/Screenshot%202025-10-22%20195642.png)



## 🚀 Features

### 🗨️ 1. Chatbot
A conversational chatbot powered by **Gemini Pro**, capable of answering questions, explaining concepts, and holding context-aware conversations.

### 🖼️ 2. Image Captioning
Upload an image, and the app will generate a creative caption for it using **Gemini Vision (gemini-2.5-pro)**.

### ✍️ 3. Text Embeddings
Generate embeddings for any given text using **Gemini Embedding Model (gemini-embedding-001)** — useful for similarity search or NLP tasks.

### ❓ 4. Ask Questions
Ask direct questions, and get concise and intelligent answers from **Gemini Pro**.

---

## 🧠 Tech Stack

- **Python 3.9+**
- **Streamlit** – UI framework
- **Google Generative AI SDK (Gemini API)**
- **Pillow (PIL)** – for image handling
- **dotenv** – for managing API keys securely
- **streamlit-option-menu** – for sidebar navigation

---

---

## 🔑 Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/gemini_ai_app.git
cd gemini_ai_app

```

2️⃣ Create and Activate a Virtual Environment
```
python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Mac/Linux
```

3️⃣ Install Dependencies
```
pip install -r requirements.txt
```
4️⃣ Add Your Google API Key
```

Create a .env file in the project root:

GOOGLE_API_KEY=your_google_api_key_here
```
5️⃣ Run the App
```
streamlit run app.py
```
## 🧩 How It Works

The `gemini_utility.py` file handles all API calls:

- `load_model()` → Loads Gemini Pro.
- `gemini_vision_res()` → Generates captions from images.
- `embeding_res()` → Returns embeddings for a given text.
- `ques_res()` → Generates answers for user questions.

The Streamlit interface (`app.py`) provides:

- Sidebar menu with navigation
- Chat interface
- Image uploader
- Input fields for embeddings and Q&A

