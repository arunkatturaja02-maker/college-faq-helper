# Design Document

## 1. Project Name
College FAQ Helper

## 2. Project Objective
To help college students get answers to common college-related questions quickly.

## 3. Technologies Used
- Frontend: HTML and CSS
- Backend: Python Flask
- FAQ Storage: Markdown file (faq.md)
- AI Integration: Gemini API (separate learning exercise)

## 4. System Architecture

### Workflow
1. Student opens the website.
2. Student enters a college-related question.
3. Flask backend receives the question.
4. The system searches the FAQ content.
5. If a matching answer is found, it displays the answer.
6. If no answer is found, it displays an unknown-question message.

## 5. Main Components

### Frontend
- HTML page
- Question input field
- Submit button
- Answer display area

### Backend
- Python Flask application
- Receives student questions
- Checks FAQ keywords
- Returns the matching answer

### FAQ Storage
- Stores college questions and answers in faq.md.
- Contains information such as library timings and college rules.

## 6. Security
- Do not expose API keys.
- Do not collect personal student information.
- Use approved college FAQ information.

## 7. Limitations
- Limited FAQ questions.
- Keyword matching may not understand every sentence.
- AI integration is not yet connected to the main FAQ website.

## 8. Future Improvements
- Improve question matching.
- Integrate AI into the main application.
- Add database support.
- Improve the user interface.

## 9. Conclusion
This design explains the basic architecture and workflow of the College FAQ Helper application.

Approved by: [Teacher/Team Name]
Date: [Approval Date]