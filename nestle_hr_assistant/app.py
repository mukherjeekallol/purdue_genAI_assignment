import os
import gradio as gr
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain.chains import ConversationalRetrievalChain
from langchain_openai import ChatOpenAI
from langchain_community.document_loaders import PyPDFLoader
import PyPDF2


# Load environment variables
load_dotenv()

class NestleHRChatbot:
    def __init__(self):
        self.chat_history = []
        self.chain = None
        self.initialize_chatbot()

    def initialize_chatbot(self):
        # Initialize OpenAI embeddings
        embeddings = OpenAIEmbeddings()
        
        # Load and process PDF documents from the data directory
        documents = self.load_documents("data")
        
        # Create vector store
        vectorstore = Chroma.from_documents(documents, embeddings)
        
        # Create conversation chain
        self.chain = ConversationalRetrievalChain.from_llm(
            ChatOpenAI(temperature=0.7),
            vectorstore.as_retriever(),
            return_source_documents=True
        )

    def load_documents(self, directory):
        documents = []
        for filename in os.listdir(directory):
            if filename.endswith('.pdf'):
                file_path = os.path.join(directory, filename)
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
        
        # Split documents into chunks
        text_splitter = CharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        return text_splitter.split_documents(documents)

    def get_response(self, question, history):
        if not question:
            return ""
        
        # Format chat history (handle empty or malformed history)
        chat_history = []
        if history:
            try:
                chat_history = [(str(h[0]), str(h[1])) for h in history if len(h) >= 2]
            except (IndexError, AttributeError):
                chat_history = []
        
        # Get response from the chain
        result = self.chain({"question": question, "chat_history": chat_history})
        
        # Update chat history
        self.chat_history.append((question, result["answer"]))
        
        return result["answer"]

def create_demo():
    chatbot = NestleHRChatbot()
    
    def chat_response(message, history):
        bot_message = chatbot.get_response(message, history)
        return bot_message
    
    demo = gr.ChatInterface(
        fn=chat_response,
        title="Nestlé HR Assistant",
        description="I can help you with questions about HR policies, procedures, and guidelines.",
        theme="soft",
        examples=[
            "What is Nestlé's policy on annual leave?",
            "How does the performance review process work?",
            "What are the working hours policies?"
        ],
        retry_btn="Retry",
        undo_btn="Undo",
        clear_btn="Clear"
    )
    
    return demo

if __name__ == "__main__":
    demo = create_demo()
    demo.launch(share=False)  # Running locally only