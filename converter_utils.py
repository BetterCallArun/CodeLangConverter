import os
from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import GoogleGenerativeAI
from langchain.prompts.prompt import PromptTemplate

# configure gemini - api key
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]
llm = GoogleGenerativeAI(model="gemini-pro", google_api_key=GEMINI_API_KEY)


def convert(input_language, output_language, input_text):
    template = """Convert the following code snippet from the '{input_language}' programming language to the '{output_language}' programming language. Make sure all the functionalities of the original code are preserved in the target language. Maintain proper indentation in output code and only return the code snippet. Do not include ``` in your response.
    Original Programming Language:{input_language}\nTarget Programming Language:{output_language}\nCode Snippet:{input_text}\n\n
    Example:Original Programming Language:Python\nTarget Programming Language:Java\nCode Snippet:print("Hello World")\nOutput: 
    public class HelloWorld {{ 
        public static void main(String[] args) {{ 
            System.out.println("Hello World"); 
            }} 
    }}"""
    prompt = PromptTemplate.from_template(template)
    
    chain = prompt | llm

    response = chain.invoke(
        {
            "input_language": input_language,
            "output_language": output_language,
            "input_text": input_text
        }
    )

    print("Converted code: ",response)

    return response