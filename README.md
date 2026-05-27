Overview

The AI Career Assistant is a machine learning-based Streamlit web application that suggests suitable career paths based on user-provided skills. It works completely offline using a trained ML model and vectorizer, making it fast, lightweight, and API-independent.

Features
	• 🎯 Predicts best-fit career based on skills input 
	• 🧠 Offline ML model (no API required) 
	• 🧹 Clean preprocessing of text data 
	• 🖥️ Interactive Streamlit UI 
	• 🔄 Reset functionality for easy input clearing 
	• 🎨 Custom dark-themed UI 
	• ⚡ Fast predictions using pre-trained model

Tech Stack
💻 Frontend
	• Streamlit (UI framework) 
	• HTML/CSS (custom styling inside Streamlit) 
🧠 Machine Learning
	• Scikit-learn 
	• TF-IDF Vectorizer (text feature extraction) 
	• Classification Model (trained ML model) 
🐍 Backend / Logic
	• Python 
	• Pickle (model serialization) 
	• OS module (file handling)

How It Works (Project Flow)
	1. User Input 
		○ User enters skills in a text box (e.g., Python, ML, SQL) 
	2. Text Preprocessing 
		○ Input is cleaned using a custom preprocessing function 
		○ Removes noise, standardizes text 
	3. Feature Extraction 
		○ TF-IDF vectorizer converts text into numerical format 
	4. Model Prediction 
		○ Pre-trained ML model predicts the most suitable career 
	5. Output Display 
		○ Streamlit displays predicted career instantly
		
		
Model Details
	• Algorithm Used: (e.g., Logistic Regression / SVM / Random Forest) 
	• Training Data: Skill-to-career dataset 
	• Feature Engineering: TF-IDF Vectorization 
	• Output: Single-label classification (career prediction) 
	• Format: Saved using pickle


Future Improvements
	• Resume upload feature (PDF parsing) 
	• Multi-career recommendation system 
	• Job recommendation API integration


Author

Romaisa Tahir
AI / ML Developer
(Python | Machine Learning | Deep Learning | AI Projects)
