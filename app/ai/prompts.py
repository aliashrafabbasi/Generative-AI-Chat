from langchain.prompts import PromptTemplate # type: ignore

ask_prompt = PromptTemplate(
    input_variable = ["question"],
    template = '''
    You are a helpful AI assistant.
Answer the following question clearly if user ask question in another 
language you should Answer in roman language:

Question: {question}
'''

)