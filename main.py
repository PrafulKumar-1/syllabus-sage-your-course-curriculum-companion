import nltk
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()

def LemTokens(tokens):
    return [lemmatizer.lemmatize(token) for token in tokens]

remove_punct_dict = dict((ord(punct), None) for punct in ".,;:!?'\"()")

def LemNormalize(text):
    return LemTokens(nltk.word_tokenize(text.lower().translate(remove_punct_dict)))

# Sample syllabus data (replace with actual data loading)
syllabus_data = {
    "CS101": {
        "description": "Introduction to Computer Science. This course covers fundamental programming concepts.",
        "grading_policy": "40% Assignments, 30% Midterm, 30% Final Exam",
        "assignment_deadlines": "Assignments are due every Friday at 11:59 PM.",
        "required_materials": "Textbook: 'Computer Science: A Structured Approach'",
        "instructor": "Dr. Smith",
        "office_hours": "Mondays 2-4 PM"
    },
    "MATH201": {
        "description": "Calculus I. Introduction to differential and integral calculus.",
        "grading_policy": "25% Homework, 35% Midterm, 40% Final Exam",
        "assignment_deadlines": "Homework is due every Wednesday at 11:59 PM.",
        "required_materials": "Textbook: 'Calculus: Early Transcendentals'",
        "instructor": "Dr. Jones",
        "office_hours": "Tuesdays 10 AM - 12 PM"
    },
    "ENG101": {
        "description": "Freshman Composition. Focus on writing and rhetoric.",
        "grading_policy": "30% Essays, 30% Midterm, 40% Final Project",
        "assignment_deadlines": "Essays are due as specified on the course website.",
        "required_materials": "Reader: 'The Norton Field Guide to Writing'",
        "instructor": "Dr. Brown",
        "office_hours": "Wednesdays 1-3 PM"
    }
}

# Preprocess the syllabus data into a format suitable for the chatbot
corpus = []
course_names = []
for course, details in syllabus_data.items():
    course_names.append(course)
    corpus.append(details["description"])
    corpus.append(details["grading_policy"])
    corpus.append(details["assignment_deadlines"])
    corpus.append(details["required_materials"])
    corpus.append(f"Instructor: {details['instructor']}")
    corpus.append(f"Office Hours: {details['office_hours']}")

# Chatbot response function
def chatbot_response(user_input):
    user_input = user_input.lower()
    sentence_tokens = corpus[:] # Create a copy to avoid modifying the original
    sentence_tokens.append(user_input)

    tfidf = TfidfVectorizer(tokenizer=LemNormalize, stop_words='english')
    tfidf_matrix = tfidf.fit_transform(sentence_tokens)

    vals = cosine_similarity(tfidf_matrix[-1], tfidf_matrix)
    idx = vals.argsort()[0][-2]
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-2]

    if(req_tfidf==0):
        return "I am sorry! I don't understand."
    else:
        return sentence_tokens[idx]

# Example usage (no user input allowed, so we simulate a query)
user_query = "What is the grading policy for CS101?"
print(f"User Query: {user_query}")
response = chatbot_response(user_query)
print(f"Chatbot Response: {response}")

user_query = "When is the homework due for MATH201?"
print(f"User Query: {user_query}")
response = chatbot_response(user_query)
print(f"Chatbot Response: {response}")

user_query = "What textbook is required for ENG101?"
print(f"User Query: {user_query}")
response = chatbot_response(user_query)
print(f"Chatbot Response: {response}")

user_query = "Who is the instructor for CS101?"
print(f"User Query: {user_query}")
response = chatbot_response(user_query)
print(f"Chatbot Response: {response}")