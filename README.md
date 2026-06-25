# AI Customer Support Chatbot

**Author:** Reyajul Alam  
**Project Type:** Python + Streamlit + Google Gemini Customer Support Assistant  
**Goal:** Build a professional, interview-ready AI chatbot that can answer common customer support queries in a realistic and user-friendly way.

This project demonstrates how modern AI can be used to improve customer support operations by combining natural language generation, lightweight business logic, and a simple web interface. It is designed not only to function as a working demo, but also to serve as a strong portfolio project for technical interviews, internships, and junior developer roles.

---

## 1. Project Overview

### What the chatbot does
This chatbot acts as a digital support assistant for an e-commerce company named ABC Store. It allows users to ask questions about orders, refunds, deliveries, payments, account access, and general store-related inquiries. The chatbot responds in natural language and follows predefined company policies.

### The business problem it solves
Customer support teams often face repetitive questions every day. These include order tracking, refund policy questions, delivery delays, payment issues, and password recovery requests. A chatbot can reduce the workload on human support agents by handling common questions instantly and consistently.

### Why AI is useful in customer support
AI is useful because it can:
- Respond to customers in real time
- Understand natural language instead of requiring rigid commands
- Scale to many users at once
- Reduce human workload for repetitive questions
- Deliver consistent responses based on company policy
- Improve response speed and customer satisfaction

In this project, AI is used to generate helpful, friendly responses while keeping the system grounded by business rules and company policies.

---

## 2. Features

The project includes the following implemented features:

- AI-powered responses using Google Gemini
  - The chatbot uses Gemini to create human-like responses for customer support queries.

- Conversation memory
  - The app remembers chat history during the active browser session.
  - This improves continuity and makes the assistant feel more conversational.

- Query categorization
  - Each incoming user message is classified into a category such as Order Query, Refund Query, Delivery Query, Payment Query, Account Query, or General Inquiry.
  - This allows the chatbot to tailor its response based on intent.

- Sentiment analysis
  - User messages are analyzed for positive, neutral, or negative sentiment.
  - Sentiment is shown in the UI as a badge for better support context.

- Customer support knowledge base
  - Company policies such as refund window, delivery time, order tracking requirements, and support contact information are stored in the app.
  - These rules are injected into the AI prompt so responses remain policy-aware.

- Chat history
  - Every user and assistant message is stored and displayed in the interface.
  - Users can continue a conversation naturally.

- Export chat functionality
  - The full conversation can be exported as a plain text file into the exports folder.
  - This is useful for support team records and demos.

- Streamlit interface
  - The application provides a modern, simple chat UI that is easy to run and easy to explain.

- Error handling
  - The app catches common issues such as missing API keys, API failures, and invalid model responses.
  - Friendly messages are shown instead of crashing the interface.

- Session management
  - Streamlit session state is used to store chat history and service state for the active user session.
  - The chat can also be cleared manually from the sidebar.

---

## 3. Architecture

The application follows a simple layered architecture.

### User Interface Layer
This layer is responsible for interacting with the user.
- Built with Streamlit
- Displays messages, sidebar, buttons, and chat input
- Handles user prompts and renders responses

### Business Logic Layer
This layer processes incoming messages before they reach the AI model.
- Query categorization
- Sentiment detection
- Session memory handling
- Export logic

### AI Layer
This layer is responsible for response generation.
- Uses Google Gemini
- Receives the user message, category, and conversation context
- Produces the final assistant reply

### Knowledge Base Layer
This layer provides structured company information.
- Refund policy
- Delivery policy
- Support contact details
- System prompt rules for consistent responses

### ASCII Architecture Diagram

```text
User
  │
  ▼
Streamlit UI (app.py)
  │
  ▼
Chatbot Controller / Session Logic
  ├── Query Categorizer
  ├── Sentiment Analyzer
  └── Chat History Manager
  │
  ▼
Gemini Service
  │
  ├── System Prompt
  ├── Company Policies
  ├── Conversation History
  └── Detected Category
  │
  ▼
AI Response Generation
  │
  ▼
Displayed in Streamlit Chat Interface
```

---

## 4. Project Folder Structure

```text
customer_support_chatbot/
├── app.py
├── requirements.txt
├── README.md
├── .env
├── chatbot/
│   ├── __init__.py
│   ├── categorizer.py
│   ├── gemini_service.py
│   ├── knowledge_base.py
│   ├── sentiment.py
└── exports/
```

### File-by-file explanation

#### app.py
- Purpose: Main entry point of the Streamlit application
- Responsibilities:
  - Creates the chat UI
  - Handles session state
  - Reads user input
  - Calls the categorizer and sentiment logic
  - Sends requests to Gemini
  - Displays the final response
- Why it exists: It links all parts of the system together in a single user-facing application.

#### chatbot/__init__.py
- Purpose: Marks the chatbot package
- Responsibilities: Allows Python to treat the folder as a module package
- Why it exists: It makes imports like chatbot.gemini_service possible.

#### chatbot/categorizer.py
- Purpose: Classifies each user message into a support category
- Responsibilities:
  - Detects keywords such as refund, delivery, order, payment, account
  - Returns a category string
- Why it exists: This helps the chatbot understand the intent behind the message.

#### chatbot/gemini_service.py
- Purpose: Handles communication with the Google Gemini API
- Responsibilities:
  - Configures the Gemini client
  - Builds prompts
  - Sends requests to the model
  - Handles fallback behavior and friendly error messages
- Why it exists: This is the core AI integration layer of the project.

#### chatbot/knowledge_base.py
- Purpose: Stores company policy information and the system prompt
- Responsibilities:
  - Defines company name and policies
  - Builds the system instruction used by Gemini
- Why it exists: This keeps responses grounded in business rules and prevents hallucination.

#### chatbot/sentiment.py
- Purpose: Applies lightweight sentiment detection
- Responsibilities:
  - Checks for positive and negative keywords
  - Returns Positive, Neutral, or Negative
- Why it exists: This adds a basic layer of emotion-aware support context.

#### requirements.txt
- Purpose: Declares Python dependencies needed for the app
- Responsibilities:
  - Lists Streamlit, Gemini SDK, and dotenv support
- Why it exists: It allows anyone to install the project dependencies easily.

#### README.md
- Purpose: Explains the project to both developers and interviewers
- Responsibilities:
  - Documents setup, architecture, features, and interview answers
- Why it exists: It makes the project easier to understand and present professionally.

#### exports/
- Purpose: Stores exported chat transcripts
- Responsibilities:
  - Saves conversation history as text files
- Why it exists: It provides a simple record-keeping feature for support interactions.

---

## 5. Technologies Used

### Python
- What it is: A high-level, readable programming language widely used in AI and automation projects.
- Why it was selected: Python is beginner-friendly, powerful, and has excellent support for AI libraries.
- Advantages:
  - Easy syntax
  - Large ecosystem
  - Excellent for rapid development
  - Strong community support

### Streamlit
- What it is: A Python framework for building interactive web apps quickly.
- Why it was selected: It allowed the project to have a polished chat interface with minimal frontend code.
- Advantages:
  - Very fast to build with
  - No need for complex JavaScript or HTML
  - Great for ML and AI demos

### Google Gemini API
- What it is: A generative AI model from Google that can understand and generate text.
- Why it was selected: It provides strong language generation capabilities and can be integrated into Python apps easily.
- Advantages:
  - Natural conversational responses
  - Good general reasoning ability
  - Works well for chatbot-style applications

### python-dotenv
- What it is: A Python package that loads environment variables from a .env file.
- Why it was selected: It keeps sensitive information such as API keys out of the source code.
- Advantages:
  - Better security
  - Easier configuration
  - Cleaner code

---

## 6. How the Chatbot Works

The chatbot works through a clear sequence of steps:

### Step 1: User enters a query
The user types a message such as “Where is my order?” or “I want a refund.”

### Step 2: Query categorization runs
The message is checked against keyword patterns to determine the category.
Example:
- “refund” → Refund Query
- “tracking” → Delivery Query
- “payment failed” → Payment Query

### Step 3: Sentiment analysis runs
The app checks whether the message sounds positive, neutral, or negative.
Example:
- “Thank you, this helped!” → Positive
- “I have a question” → Neutral
- “This is terrible and frustrating” → Negative

### Step 4: Knowledge base context is prepared
Relevant company information is loaded from the knowledge base, such as policies and support contact details.

### Step 5: Prompt is constructed
The app builds a prompt containing:
- The detected category
- Short conversation history
- The latest user message
- Company policy instructions

### Step 6: Gemini generates a response
The prompt is sent to Gemini, which generates a polished customer-support style answer.

### Step 7: Response is displayed in the UI
The chatbot shows the response in the chat interface and stores it in the session history.

This process creates a complete experience from user input to AI-generated support response.

---

## 7. Prompt Engineering

Prompt engineering is the process of designing instructions that guide the AI toward better, more reliable outputs.

### System prompt
The system prompt is the main instruction given to Gemini. It tells the model:
- Who it is
- What role it should play
- Which company policies must be followed
- How it should answer customers

In this project, the system prompt is stored in chatbot/knowledge_base.py and defines the assistant as a professional support helper for ABC Store.

### User prompt
The user prompt contains the latest customer message. This is the immediate request the model needs to answer.

### Context injection
Context injection means adding extra useful information before sending the request to Gemini.
In this project, that includes:
- Detected category
- Previous conversation turns
- Company policies

### Why prompt engineering is important
Prompt engineering matters because it helps the model:
- Stay consistent
- Follow rules
- Avoid hallucinating unsupported information
- Produce more helpful and structured replies
- Match the style expected by the business

Without good prompt design, the model may answer too broadly, ignore policies, or produce generic replies.

---

## 8. Gemini Integration

### What Gemini is
Gemini is Google’s family of generative AI models designed for understanding and generating text. It can be used for chatbots, summarization, Q&A, and many other natural language tasks.

### Why Gemini was used
Gemini was selected because it provides strong language generation capabilities and can be integrated easily into Python projects. In a customer support app, it is valuable because it can understand customer intent and generate natural, helpful responses.

### How API calls work
The workflow is:
1. The app loads the API key from the environment
2. The request is built with instructions and context
3. The prompt is sent to the Gemini model
4. The model returns a generated response
5. The response is shown in the UI and saved to history

### Request and response lifecycle
- User message is received
- Category and sentiment are computed
- A prompt is built
- The Gemini service sends the prompt
- The response is returned and displayed

This is the core AI layer of the project.

---

## 9. Query Categorization Logic

### What categorization means
Query categorization is the process of identifying the type of customer request so the chatbot can respond more appropriately.

### Categories used
The project uses the following categories:
- Order Query
- Refund Query
- Delivery Query
- Payment Query
- Account Query
- General Inquiry

### How categories are detected
The categorizer checks for keywords in the user message.
For example:
- “refund” or “return” → Refund Query
- “delivery” or “tracking” → Delivery Query
- “payment” or “invoice” → Payment Query
- “account” or “password” → Account Query
- “order” or “order ID” → Order Query

### Example inputs
- “Where is my order?” → Order Query
- “I want money back” → Refund Query
- “When will my package arrive?” → Delivery Query
- “My card was charged twice” → Payment Query
- “I forgot my password” → Account Query
- “What are your store hours?” → General Inquiry

---

## 10. Sentiment Analysis Logic

### Positive sentiment
Positive sentiment indicates the customer is happy, thankful, or satisfied.
Examples:
- “Thank you, that helped.”
- “Great service.”

### Neutral sentiment
Neutral sentiment indicates a simple informational or balanced message.
Examples:
- “Where is my order?”
- “What is your refund policy?”

### Negative sentiment
Negative sentiment indicates frustration, anger, disappointment, or complaint.
Examples:
- “This is unacceptable.”
- “I am very upset.”
- “My package is late and this is terrible.”

### How sentiment is calculated
A simple keyword-based method is used:
- Positive words increase the positive score
- Negative words increase the negative score
- If negative words outnumber positive words, the message is marked Negative
- If positive words outnumber negative words, it is marked Positive
- Otherwise it is Neutral

This is lightweight, easy to explain, and useful for demo purposes.

---

## 11. Error Handling

The application includes basic but practical error handling.

### API failures
If the Gemini API fails, the app does not crash. Instead, it returns a friendly message to the user.

### Empty messages
If the user submits an empty or blank message, the app avoids sending invalid requests.

### Invalid responses
If the AI model produces an empty or faulty response, the application handles it gracefully and returns a fallback message.

### Timeout handling
The current version catches common runtime and API exceptions and provides fallback behavior. In a production version, explicit timeout configuration and retry logic could be added for better robustness.

---

## 12. Security Considerations

Security is important in AI applications because they often rely on API keys and sensitive data.

### Environment variables
The project uses environment variables for configuration. The Gemini API key is loaded from a .env file instead of being hardcoded into the code.

### API key protection
Best practices include:
- Never commit API keys to GitHub
- Keep the .env file local
- Store secrets in secure environment management tools in real deployments

### Secure coding practices
The project follows simple security-friendly principles:
- No hardcoded secrets in source code
- Minimal use of sensitive data in prompts
- Clear separation of configuration from logic

---

## 13. Installation Guide

### Prerequisites
Make sure you have:
- Python 3.9 or higher
- A Google AI Studio account
- A Gemini API key

### Step 1: Create a virtual environment

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install the dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Create a .env file
In the project root, create a file named .env and add:

```env
GEMINI_API_KEY=your_api_key_here
```

You can get a free Gemini API key from Google AI Studio.

### Step 4: Run the app
```bash
streamlit run app.py
```

If Streamlit is not recognized, use:
```bash
python -m streamlit run app.py
```

---

## 14. Running the Project

From the project root, run:

```bash
python -m streamlit run app.py
```

### What should happen after running
- A local web browser window should open
- The Streamlit app will load the support chatbot UI
- You can type questions into the chat input
- The assistant will respond based on the query category, sentiment, and company policies

The app usually runs at:
```text
http://localhost:8501
```

---

## 15. Sample Queries

Here are sample customer support questions you can test:

1. Where is my order?
2. I want a refund for my purchase.
3. My package has not arrived yet.
4. How long does delivery usually take?
5. My payment failed during checkout.
6. I forgot my password.
7. Can I track my shipment?
8. I need help with my account.
9. I was charged twice.
10. How do I return an item?
11. My order status says processing.
12. I need the support email address.
13. What is your refund policy?
14. Can you help me cancel my order?
15. I did not receive my package.
16. My tracking link is not working.
17. I need to update my email address.
18. The product arrived damaged.
19. How can I contact support?
20. I think my order is delayed.
21. I want to change my shipping address.
22. I cannot log in to my account.
23. Why was I charged for shipping?
24. Can I get a refund after 7 days?
25. I need help with my billing issue.

---

## 16. Expected Outputs

Example chatbot responses:

### Example 1
User: “Where is my order?”  
Assistant: “I can help with that. Please share your Order ID so I can check the current order status.”

### Example 2
User: “I want a refund.”  
Assistant: “Refunds are available within 7 days of delivery. Please provide your Order ID so I can help you with the next step.”

### Example 3
User: “My package is late.”  
Assistant: “I’m sorry for the delay. Delivery usually takes 3-5 business days. If your package is still pending, please contact support with your Order ID.”

### Example 4
User: “My payment failed.”  
Assistant: “I’m sorry that your payment did not go through. Please check your payment details or contact support for further assistance.”

### Example 5
User: “I forgot my password.”  
Assistant: “I can help with that. Please contact support or use the account recovery options available on the login page.”

---

## 17. Future Enhancements

This project is already functional, but there are many realistic ways to improve it.

- Database integration
  - Store conversations and user profiles in a database instead of session memory only.

- Ticket generation
  - Convert unresolved issues into support tickets automatically.

- RAG architecture
  - Add retrieval-augmented generation so the chatbot can pull from a larger knowledge base dynamically.

- Multi-language support
  - Allow customers to interact in different languages.

- Voice chatbot
  - Add speech-to-text and text-to-speech capabilities.

- Authentication and user context
  - Connect the bot to a real user account system.

- Analytics dashboard
  - Track common issues, sentiment trends, and user satisfaction.

- Better fallback logic
  - Add retry mechanisms and more robust error recovery.

---

## 18. Interview Questions and Answers

Below is a strong interview preparation section that you can use directly.

### Project Questions

1. Question: Explain your project in simple terms.  
   Answer: I built an AI-powered customer support chatbot for an e-commerce company. It helps customers ask questions about orders, refunds, payments, delivery, and account issues. The chatbot uses Python, Streamlit, and Google Gemini to answer questions naturally while following company policies.

2. Question: What problem does your project solve?  
   Answer: It solves the problem of repetitive support queries by providing instant answers for common customer issues. This reduces the workload for support agents and improves response speed.

3. Question: Why is this project useful?  
   Answer: It demonstrates how AI can improve service operations by being available 24/7, responding quickly, and scaling to many users at once.

4. Question: What makes your project different from a basic chatbot?  
   Answer: It combines AI generation with business logic, category detection, sentiment analysis, and policy-aware prompting. That makes it more realistic than a simple rule-based assistant.

5. Question: How would you explain your project to a non-technical interviewer?  
   Answer: I created a smart virtual support assistant that helps customers with everyday issues like tracking orders or asking about refunds. It responds like a support agent and uses AI to make the conversation feel natural.

### Python Questions

6. Question: Why did you choose Python for this project?  
   Answer: Python is simple, readable, and widely used in AI and machine learning. It has strong libraries for web apps and AI integrations, which made it ideal for this project.

7. Question: What is a function in Python?  
   Answer: A function is a reusable block of code that performs a specific task. In this project, functions are used to categorize queries, detect sentiment, generate prompts, and handle responses.

8. Question: What are modules in Python?  
   Answer: Modules are files that contain Python code. They help organize the codebase into smaller parts. In this project, the chatbot logic is split into modules such as categorizer.py, gemini_service.py, and sentiment.py.

9. Question: Why is modular code useful?  
   Answer: Modular code is easier to maintain, test, debug, and extend. It also makes collaboration and future enhancements much easier.

10. Question: What is the role of app.py in your project?  
    Answer: app.py is the main application file. It handles the Streamlit UI, session state, message rendering, and coordinates the other modules.

### AI Questions

11. Question: What is Generative AI?  
    Answer: Generative AI refers to models that can generate new content such as text, images, or code based on input prompts.

12. Question: What is an LLM?  
    Answer: An LLM, or Large Language Model, is a large-scale AI model trained on massive amounts of text to understand and generate language.

13. Question: What is prompt engineering?  
    Answer: Prompt engineering is the practice of designing clear and structured instructions so the AI gives better, more relevant responses.

14. Question: Why is context important in AI chatbots?  
    Answer: Context helps the model understand what the user is talking about and maintain continuity across conversation turns.

15. Question: What is the difference between a generic AI response and a domain-specific response?  
    Answer: A domain-specific response is grounded in business rules, company policies, and relevant context. That makes it more accurate and actionable.

### Gemini Questions

16. Question: What is Gemini?  
    Answer: Gemini is Google’s family of generative AI models that can understand and generate text for tasks like chat, search, summarization, and coding assistance.

17. Question: Why did you choose Gemini for this project?  
    Answer: Gemini offered strong language generation and simple integration through the Python SDK, which made it suitable for building a conversational assistant quickly.

18. Question: How does Gemini generate responses?  
    Answer: Gemini takes a prompt as input, uses its trained language understanding, and generates a response based on the instructions and context provided.

19. Question: How did you make Gemini responses more reliable?  
    Answer: I used a system prompt with company rules, added user context, and included category information so the model could answer in a policy-aware manner.

20. Question: What are the limitations of using Gemini directly?  
    Answer: It can still produce generic or incorrect responses if the prompt is weak or the business context is missing. That is why good prompt design and policy grounding are important.

### Chatbot Questions

21. Question: What is the difference between a rule-based chatbot and an AI chatbot?  
    Answer: A rule-based chatbot follows predefined rules and patterns, while an AI chatbot can understand natural language and generate more flexible responses.

22. Question: How does your chatbot remember context?  
    Answer: It uses Streamlit session state to store conversation messages during the active session.

23. Question: Why is conversation history useful?  
    Answer: It makes the interaction feel more natural and helps the assistant answer follow-up questions consistently.

24. Question: What happens if the user asks something outside the supported scope?  
    Answer: The chatbot falls back to a general response and can direct the user to support contact details when needed.

25. Question: How would you handle multi-turn conversations in a production system?  
    Answer: I would use a database-backed conversation store, user context, and a more advanced memory strategy.

### Streamlit Questions

26. Question: Why did you use Streamlit?  
    Answer: Streamlit makes it easy to build interactive web interfaces for Python projects without needing complex frontend code.

27. Question: How does Streamlit work?  
    Answer: Streamlit allows developers to write Python scripts that render UI elements such as text, buttons, chat inputs, and charts directly in a web app.

28. Question: What is session state in Streamlit?  
    Answer: Session state stores values across reruns so the app can remember data like the chat history and the Gemini service object.

29. Question: Why is Streamlit good for demos?  
    Answer: It is fast to build with, simple to deploy, and ideal for showcasing AI applications.

### Architecture Questions

30. Question: Explain the flow of your project.  
    Answer: The user enters a message, the app categorizes it, analyzes sentiment, builds the prompt, sends it to Gemini, and finally displays the response in the chat UI.

31. Question: What is the role of the knowledge base layer?  
    Answer: It provides structured policy information so the chatbot stays aligned with the company’s rules.

32. Question: Why do you separate the logic into modules?  
    Answer: Separation of concerns makes the system easier to understand, manage, and extend.

33. Question: How would you scale this architecture?  
    Answer: I would move to a backend service, add a database, enable user authentication, and deploy the app using cloud infrastructure.

### Improvement Questions

34. Question: What would you improve if you had more time?  
    Answer: I would improve the architecture by adding a database, better memory management, stronger error recovery, and a more advanced retrieval system for knowledge.

35. Question: How would you make this chatbot more production-ready?  
    Answer: I would add authentication, logging, monitoring, analytics, evaluation pipelines, and robust infrastructure.

36. Question: How would you handle more complex customer issues?  
    Answer: I would combine the chatbot with a ticketing or escalation system so unresolved cases can be handed off to a human agent.

37. Question: What if the AI gives an incorrect answer?  
    Answer: I would add guardrails, policy checks, fallback logic, and human review for sensitive cases.

### Behavioral Questions

38. Question: What was the biggest challenge you faced while building this project?  
    Answer: The biggest challenge was making sure the responses stayed policy-aware while still sounding natural and helpful. This required careful prompt design and system instructions.

39. Question: What did you learn from this project?  
    Answer: I learned how to connect AI models to a real application, structure a Python project cleanly, and design prompts that guide behavior effectively.

40. Question: Why should someone hire you based on this project?  
    Answer: Because this project shows that I can build an end-to-end AI application, connect real APIs, think about user experience, and explain technical decisions clearly.

41. Question: How would you present this project in an interview?  
    Answer: I would focus on the problem, the architecture, the technologies used, the AI integration, and the business value of the solution.

42. Question: What would you do differently if you started over?  
    Answer: I would build the system with a stronger backend-first architecture from the start, especially for logging, scaling, and persistence.

---

## 19. 2-Minute Interview Explanation

Here is a concise explanation you can say in an interview:

“I built an AI-powered customer support chatbot for an e-commerce company using Python, Streamlit, and Google Gemini. The chatbot helps users ask questions about orders, refunds, delivery, payments, and accounts. It uses a simple pipeline where the app first categorizes the query, analyzes the sentiment of the user’s message, and then builds a prompt with company policies and conversation context before sending it to Gemini. The model generates a support-style response, which is shown in the chat interface. I also added features like chat history, export functionality, and session-based memory. This project demonstrates my ability to build an end-to-end AI application, connect external APIs, and create a user-friendly experience while keeping business logic and prompt design in mind.”

---

## 20. 5-Minute Interview Explanation

Here is a more detailed version you can use for a longer discussion:

“I created an AI customer support chatbot as a portfolio project to demonstrate how generative AI can be applied to a real-world business problem. The app is built with Python and Streamlit, and it uses Google Gemini to generate natural language responses for customer support queries. The main purpose of the system is to help customers quickly ask questions about common issues such as order status, delivery delays, refund eligibility, payment failures, and account access. Instead of relying only on static rule-based answers, the chatbot uses AI to respond in a more human-like and flexible way.

The architecture is simple but practical. The front end is built with Streamlit, which provides a chat interface and supports session state. When a user sends a message, the application first classifies the intent of the query into categories like order, refund, delivery, payment, or account. It also performs lightweight sentiment analysis to detect whether the user sounds positive, neutral, or negative. This metadata is then combined with company policies and recent conversation history to build a context-aware prompt for Gemini.

The Gemini service is the core AI layer of the system. It receives the prompt, generates a response, and returns it to the UI. I also included a knowledge base module that stores important company policies such as refund rules, delivery time estimates, and support contact information. These policies are included in the system prompt so the model stays grounded and gives responses aligned with business rules.

In addition to the core chatbot behavior, I added features such as chat history, export functionality, and session memory. The app can export the full conversation into a text file for record keeping, and the chat history remains available during the active user session. I also implemented basic error handling so that missing API keys or API failures result in friendly messages rather than a crash.

From an interview perspective, this project shows that I understand both the software engineering side and the AI side of building applications. It shows that I can connect external APIs, design prompts carefully, structure code into modules, and create a user experience that is both functional and easy to demonstrate.”

---

## Summary

This project is a strong example of an AI-powered application that combines:
- Python programming
- AI integration
- Prompt engineering
- Business logic
- User interface design
- Problem-solving for real-world support use cases

It is suitable for:
- Portfolio projects
- Technical interviews
- Internship applications
- Junior developer evaluation
- AI application demos

If you study this README carefully, you should be able to explain the project confidently in both technical and non-technical conversations.
