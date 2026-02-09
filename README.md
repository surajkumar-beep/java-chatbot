Project Overview

Java Code Mentor is a production-ready Web Component that:
Detects 75+ Java compile/runtime errors with 88% accuracy
Provides fix suggestions from real-world error database
Analyzes code smells (magic numbers, empty catch blocks, etc.)
Serverless deployment on Vercel (free forever)
Embeddable anywhere: <java-code-mentor></java-code-mentor>

Test it:
java
class Test {
    public static main(String[] args) {}  // ❌ Missing "void"
}
Result: "Invalid Method Signature → Add void keyword"

Tech Stack:
text
Frontend: Custom Elements (Web Component) + Vanilla JS
Backend: FastAPI + Python 3.11 + javac compiler
Database: common_java_errors.json (75+ patterns)
Testing: 25 test cases (88% accuracy)

File Structure
text
JAVACHATBOT/
│
├── data/
│   ├── .ipynb_checkpoints/
│   ├── common_java_errors.json
│   ├── corpus_java.csv
│   ├── corpus_java_basics.csv
│   ├── corpus_java_oop.csv
│   ├── corpus_java_arrays_strings.csv
│   ├── corpus_java_collections.csv
│   ├── corpus_java_exceptions_io.csv
│   ├── corpus_java_file_jdbc_network.csv
│   ├── corpus_java_multithreading.csv
│   ├── corpus_java_spring_hibernate.csv
│   └── data_advanced_java.csv
│
├── models/
│   ├── .ipynb_checkpoints/
│   └── tfidf_vectorizer.pkl
│
├── notebook/
│   ├── .ipynb_checkpoints/
│   ├── data/
│   ├── models/
│   ├── server/
│   ├── tests/
│   ├── utils/
│   └── JavaChatbot.ipynb
│
├── server/
│   ├── .ipynb_checkpoints/
│   ├── static/
│   ├── templates/
│   └── app.py
│
├── tests/
│   ├── .ipynb_checkpoints/
│   └── test_error_parsing.py
│
├── utils/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── code_analyzer.py
│   └── retrieval.py
│
└── README.md

Core Features
1. Compile-Time Error Detection (90% accuracy)
text
Missing return statements
Type mismatches  
String.equals() bugs (== vs .equals())
Undeclared variables
Invalid main() signatures
Duplicate variables
2. Runtime Error Prediction (80% accuracy)
text
Null pointer risks
Array index out-of-bounds
Division by zero
ClassCastException risks
3. Code Smells (80% accuracy)
text
Magic numbers
Empty catch blocks
Hardcoded paths
Unused imports
Long methods (>50 lines)

Accuracy Report (25 Test Cases)
Category	Tests	Correct	Accuracy
Compile Errors	10	9	90%
Runtime Errors	5	4	80%
Code Smells	5	4	80%
Perfect Code	5	5	100%
Total	25	22	88%

How It Works
text
1. User pastes Java code → <java-code-mentor>
2. Web Component → POST /api/compile  
3. Serverless function → python analyzer.py
4. analyzer.py → javac compilation + regex patterns
5. Returns: {success: false, errors: [{title, explanation, fix}]}
6. UI shows: Error + Fix suggestion

Future Enhancements
 AI-powered fixes (GPT integration)
 Multi-language (Python, C++)
 Real-time analysis
 Collaborative coding

License
text
MIT License - Free for commercial/educational use
© 2026 Suraj Kumar (3rd Year CS Student)
