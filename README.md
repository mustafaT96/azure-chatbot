# 🤖 Azure QnA Chatbot

This project demonstrates the creation, deployment, and testing of a **Question-Answering Chatbot** using **Microsoft Azure Language Services**.  
The chatbot is designed for an online marketplace domain where customers may ask questions about orders, delivery, refunds, and account issues.  
This chatbot is a **retrieval-based QnA system**, not an LLM, and uses Azure’s **Custom Question Answering** model.

---

## 📌 Project Overview

This chatbot was developed using Azure’s NLP capabilities to answer common customer support queries.  
The system:

- Uses **Azure Language Services** to build a custom Question Answering model
- Trains on a structured Q&A dataset (Excel file)
- Deploys the model through **Azure Bot Service**
- Allows users to test interactions via **Azure Web Chat**
- Exposes a Python API interface for programmatic querying

---

## 🛒 Domain & Use Case

The chatbot is designed for an **online marketplace**, assisting users with common queries such as:

- *How can I track my order?*  
- *Can I change my shipping address?*  
- *Do you offer refunds?*  

(Details described on page 1 of the report) 

---

## 🏗️ Resource Creation (Azure Portal)

Azure resources created include:

- Language Resource (Custom Question Answering)
- Cognitive Services workspace
- Bot Service resource

Screenshots on pages 1–2 show using Azure Language Studio and selecting **Custom Question & Answering** when creating the resource.  


---

## 🎓 Training Data

The chatbot was trained using an **Excel (.xlsx) file** containing:

- A list of customer questions  
- Their corresponding support answers  

This dataset forms the knowledge base.  
(Referenced on page 3 of the PDF) 

In Language Studio:

1. Navigate to **Manage Sources**
2. Upload the training dataset
3. Review/edit questions inside the **Edit Knowledge Base** interface

---

## 🧠 Model Creation & Knowledge Base

The knowledge base can be:

- Edited  
- Expanded  
- Updated with new Q&A pairs  

Azure automatically indexes and ranks possible answers based on the user query.  
(Page 3) 

---

## 🚀 Deployment & Bot Creation

Deployment steps (page 4): 

1. Deploy the trained QnA model
2. Select **Create a bot**
3. Provide:
   - Bot name
   - Language resource key
   - Cognitive services connection
4. Azure generates a Web Chat testing interface

---

## 💬 Testing the Chatbot (Azure Web Chat)

Users can test the chatbot by interacting through Web Chat.  
Screenshots on pages 5–7 show example conversations such as:

- Password reset  
- Order status  
- Delivery timelines  
- Shipping issues  



---

## 🐍 Python Integration

The deployed chatbot can be queried programmatically using Python.

Below is the extracted code from the PDF (page 8) that sends a question to the bot and prints the retrieved answer:

```python
from azure.core.credentials import AzureKeyCredential
from azure.ai.language.questionanswering import QuestionAnsweringClient
```

# Set up QnA credentials and endpoint

```python
endpoint = "<your-endpoint>"
key = "<your-key>"
project_name = "QuesAnsChatBot"
deployment_name = "Chat6-bot"

client = QuestionAnsweringClient(endpoint, AzureKeyCredential(key))

def generate_answer():
    question = input("Input: ")
    output = client.get_answers(
        question=question,
        project_name=project_name,
        deployment_name=deployment_name
    )

    for ans in output.answers:
        print(ans.answer)
        print("Confidence:", ans.confidence)

generate_answer()
```
