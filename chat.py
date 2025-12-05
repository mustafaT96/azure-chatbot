from azure.core.credentials import AzureKeyCredential 
from azure.ai.language.questionanswering import QuestionAnsweringClient

# Set up LUIS credentials and endpoint
endpoint = "https://fat12l0llfgv.cognitiveservices.azure.com/"
key = "your_key"
project_name = "project_name"
deployment_name = "deployment_name"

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