```markdown
# Syllabus Sage: Your Course Curriculum Companion

## Overview

Syllabus Sage is a domain-specific chatbot designed to answer student questions about university course syllabi. It provides quick and easy access to essential course information, such as grading policies, assignment deadlines, required materials, and other relevant details found within a course syllabus. This chatbot aims to streamline the process of finding information, saving students time and effort.

## How to Run

To run Syllabus Sage, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    (This command installs all the necessary Python packages listed in the `requirements.txt` file.)

3.  **Run the main script:**
    ```bash
    python main.py
    ```
    (This command executes the main program file, `main.py`, which starts the chatbot.)

## Example Output

After running `main.py`, you will be able to interact with the Syllabus Sage chatbot. You can ask questions related to a specific course syllabus.  For example:

*   **User:** "What is the grading policy for CS101?"
*   **Syllabus Sage:** "The grading policy for CS101 is: Assignments - 40%, Midterm Exam - 30%, Final Exam - 30%."

*   **User:** "When is the deadline for the first assignment in ENG201?"
*   **Syllabus Sage:** "The deadline for the first assignment in ENG201 is October 27th, 2023, at 11:59 PM."

The chatbot will attempt to extract the answer from the provided syllabi based on your question.  If the answer cannot be found, it will respond with a message indicating that it cannot find the information. The specific output will depend on the syllabi used and the questions asked.
```