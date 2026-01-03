from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")

def summarize_table(table_text):
    prompt = f'''
    Summarize the following financial table.
    Highlight trends, risks and key numbers.
    {table_text}
    '''
    return llm.invoke(prompt).content
