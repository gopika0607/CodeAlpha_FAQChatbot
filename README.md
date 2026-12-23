# 🤖 CodeAlpha FAQ Chatbot – Task 2

A Python-based FAQ Chatbot that answers user questions by finding the most relevant FAQ using **TF-IDF Vectorization** and **Cosine Similarity**.

## 📌 Project Overview

This project was developed as part of my **CodeAlpha Python Programming Internship – Task 2**.

The chatbot accepts user questions, compares them with a predefined FAQ dataset, and returns the most relevant answer. If no suitable match is found, it displays a fallback response.

## ✨ Features

- Interactive chatbot interface
- 60 predefined FAQs
- NLP-based text processing
- TF-IDF Vectorization
- Cosine Similarity for question matching
- Automatic best-match answer retrieval
- Fallback response for unknown questions
- FAQ search and expandable answers
- Flask-based backend

## 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- TF-IDF
- Cosine Similarity
- HTML
- CSS
- JavaScript
- JSON

## 📂 Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── faqs.json
├── requirements.txt
│
└── templates/
    └── index.html
```

## ⚙️ How It Works

1. FAQ questions and answers are stored in `faqs.json`.
2. TF-IDF converts FAQ questions into numerical vectors.
3. The user's question is converted into a vector.
4. Cosine Similarity compares the user question with all FAQ questions.
5. The chatbot selects the most similar FAQ and displays its answer.
6. If the similarity score is below the threshold, a fallback response is displayed.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gopika0607/CodeAlpha_FAQChatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_FAQChatbot
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## 🎯 Learning Outcomes

- Understanding basic NLP concepts
- Working with TF-IDF Vectorization
- Implementing Cosine Similarity
- Building REST-style API endpoints using Flask
- Connecting frontend and backend
- Handling JSON data
- Developing an interactive chatbot

## 👨‍💻 Internship

**Internship:** CodeAlpha – Python Programming

**Task:** Task 2 – FAQ Chatbot

**Status:** Completed ✅

---

⭐ If you find this project useful, feel free to explore the repository!
