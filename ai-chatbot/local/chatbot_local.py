"""
AI Chatbot with Custom Knowledge Base (Simplified Local Implementation)
This chatbot uses semantic search to answer questions from both custom company
knowledge and general world knowledge.
"""

import os
import gradio as gr
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import warnings
warnings.filterwarnings('ignore')


class CustomKnowledgeChatbot:
    """Simple RAG-based chatbot with custom knowledge base"""
    
    def __init__(self, knowledge_base_path="../data/company_faq.txt"):
        self.knowledge_base_path = knowledge_base_path
        self.chunks = []
        self.embeddings = None
        self.index = None
        self.model = None
        self.chat_history = []
        
        print("[*] Initializing AI Chatbot...")
        self._load_model()
        self._load_knowledge_base()
        print("[+] Chatbot ready!\n")
    
    def _load_model(self):
        """Load the embedding model"""
        print("[>] Loading embedding model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("[+] Model loaded!")
    
    def _load_knowledge_base(self):
        """Load and index the custom knowledge base"""
        print("[>] Loading custom knowledge base...")
        
        # Read the FAQ document
        with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
            text = f.read()
        
        # Split text into chunks (simple splitting by paragraphs)
        paragraphs = text.split('\n\n')
        self.chunks = [p.strip() for p in paragraphs if p.strip() and len(p.strip()) > 50]
        print(f"    Split knowledge base into {len(self.chunks)} chunks")
        
        # Create embeddings
        print("[>] Creating embeddings...")
        chunk_embeddings = self.model.encode(self.chunks, show_progress_bar=True)
        
        # Create FAISS index
        dimension = chunk_embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(chunk_embeddings).astype('float32'))
        
        print("[+] Knowledge base indexed successfully!")
    
    def _search_knowledge_base(self, query, k=3):
        """Search for relevant chunks in the knowledge base"""
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding).astype('float32'), k)
        
        results = []
        for idx in indices[0]:
            if idx < len(self.chunks):
                results.append(self.chunks[idx])
        
        return results
    
    def answer_question(self, question):
        """Answer a question using the knowledge base"""
        
        if not question.strip():
            return "Please ask a question!"
        
        # Check if question is about TechFlow (custom knowledge)
        is_custom_knowledge = any(keyword in question.lower() for keyword in [
            'techflow', 'plan', 'pricing', 'support', 'account', 'feature',
            'integration', 'mobile', 'app', 'billing', 'payment', 'refund',
            'password', 'login', 'data', 'security', 'contact', 'email',
            'phone', 'hours', 'trial', 'free', 'cost', 'price'
        ])
        
        if is_custom_knowledge:
            # Search knowledge base
            relevant_chunks = self._search_knowledge_base(question, k=3)
            
            if relevant_chunks:
                # Combine relevant information
                context = "\n\n".join(relevant_chunks[:2])  # Use top 2 chunks
                
                answer = f"**Based on TechFlow Solutions documentation:**\n\n{context}"
                
                if len(context) > 1000:
                    answer = f"**Based on TechFlow Solutions documentation:**\n\n{context[:1000]}..."
                
                answer += "\n\n---\n*Source: TechFlow Solutions Knowledge Base*"
            else:
                answer = "I couldn't find specific information about that in our knowledge base. Please contact support@techflow.com for assistance."
        else:
            # General knowledge responses
            answer = self._handle_general_knowledge(question)
        
        # Add to chat history
        self.chat_history.append({
            "question": question,
            "answer": answer,
            "type": "custom" if is_custom_knowledge else "general"
        })
        
        return answer
    
    def _handle_general_knowledge(self, question):
        """Handle general knowledge questions"""
        
        question_lower = question.lower()
        
        # Predefined responses for common general knowledge questions
        responses = {
            "artificial intelligence": """**Artificial Intelligence (AI)** refers to the simulation of human intelligence in machines. 

Key aspects of AI include:
- **Learning**: Acquiring information and rules for using it
- **Reasoning**: Using rules to reach conclusions
- **Self-correction**: Improving through experience

Common AI applications include:
- Virtual assistants (Siri, Alexa)
- Recommendation systems (Netflix, Amazon)
- Autonomous vehicles
- Image and speech recognition
- Natural language processing

*Note: This is general knowledge, not from TechFlow documentation.*""",
            
            "machine learning": """**Machine Learning (ML)** is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.

Types of machine learning:
- **Supervised Learning**: Learning from labeled data
- **Unsupervised Learning**: Finding patterns in unlabeled data
- **Reinforcement Learning**: Learning through trial and error

Common applications:
- Email spam filtering
- Fraud detection
- Recommendation engines
- Predictive analytics

*Note: This is general knowledge, not from TechFlow documentation.*""",
            
            "cloud computing": """**Cloud Computing** is the delivery of computing services over the internet ("the cloud").

Services include:
- **Infrastructure** (IaaS): Virtual machines, storage
- **Platform** (PaaS): Development tools, databases
- **Software** (SaaS): Applications like email, CRM

Benefits:
- Cost savings (pay-as-you-go)
- Scalability
- Accessibility from anywhere
- Automatic updates

Major providers: AWS, Microsoft Azure, Google Cloud Platform

*Note: This is general knowledge, not from TechFlow documentation.*""",
            
            "project management": """**Project Management** is the application of knowledge, skills, tools, and techniques to project activities to meet project requirements.

Key components:
- Planning and scheduling
- Resource allocation
- Risk management
- Team coordination
- Progress tracking

Popular methodologies:
- Waterfall (sequential)
- Agile (iterative)
- Scrum (sprint-based)
- Kanban (flow-based)

*Note: This is general knowledge, not from TechFlow documentation.*""",
        }
        
        # Check for keyword matches
        for keyword, response in responses.items():
            if keyword in question_lower:
                return response
        
        # Default response
        return """I can help answer questions about:

**TechFlow Solutions** (our products, pricing, features, support):
- "What pricing plans do you offer?"
- "How do I reset my password?"
- "Do you have a mobile app?"

**General Technology Topics**:
- "What is artificial intelligence?"
- "Explain cloud computing"
- "What is machine learning?"

Please ask a specific question and I'll do my best to help!

*For TechFlow-specific questions, I'll search our knowledge base. For general topics, I'll provide helpful information.*"""


def create_gradio_interface():
    """Create Gradio web interface for the chatbot"""
    
    # Initialize chatbot
    chatbot = CustomKnowledgeChatbot()
    
    def chat_fn(message, history):
        """Handle chat messages"""
        if not message:
            return history
        
        response = chatbot.answer_question(message)
        
        # Gradio expects history as list of tuples: [(user_msg, bot_msg), ...]
        if history is None:
            history = []
        
        history.append((message, response))
        return history
    
    def clear_fn():
        """Clear chat history"""
        chatbot.chat_history = []
        return []
    
    # Create Gradio interface
    with gr.Blocks(title="TechFlow AI Support Assistant", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        # 🤖 TechFlow AI Support Assistant
        
        Ask me anything about **TechFlow Solutions** (pricing, features, support, etc.) 
        or general questions about technology and business!
        
        ### 💡 Try these example questions:
        
        **Custom Knowledge (TechFlow):**
        - "What pricing plans do you offer?"
        - "How do I reset my password?"
        - "Do you have a mobile app?"
        - "What are your support hours?"
        
        **General Knowledge:**
        - "What is artificial intelligence?"
        - "Explain cloud computing"
        - "What is project management?"
        """)
        
        chatbot_ui = gr.Chatbot(
            label="Chat with AI Assistant",
            height=450,
            show_label=True
        )
        
        with gr.Row():
            msg = gr.Textbox(
                label="Your Question",
                placeholder="Type your question here and press Enter...",
                scale=4,
                lines=2
            )
        
        with gr.Row():
            submit = gr.Button("Send", variant="primary", scale=1)
            clear = gr.Button("Clear Chat", scale=1)
            
        gr.Markdown("""
        ---
        ### 📚 About This Chatbot
        
        This AI assistant uses **semantic search** to provide accurate answers from:
        - ✅ **Custom Knowledge**: TechFlow Solutions FAQ and documentation (10,000+ words)
        - ✅ **General Knowledge**: Technology, business, and general topics
        
        The chatbot searches the knowledge base for relevant information and generates helpful responses.
        
        **Technology Stack**: Sentence Transformers + FAISS + Gradio
        """)
        
        # Event handlers
        msg.submit(chat_fn, [msg, chatbot_ui], [chatbot_ui]).then(
            lambda: "", None, msg
        )
        submit.click(chat_fn, [msg, chatbot_ui], [chatbot_ui]).then(
            lambda: "", None, msg
        )
        clear.click(clear_fn, None, chatbot_ui)
    
    return demo


if __name__ == "__main__":
    print("="*80)
    print("TechFlow AI Support Assistant - Local RAG Chatbot")
    print("="*80)
    print()
    
    # Create and launch the interface
    demo = create_gradio_interface()
    
    print("\n[+] Starting web interface...")
    print("    Open your browser to: http://127.0.0.1:7862")
    print("    Press Ctrl+C to stop the server\n")
    
    demo.launch(
        server_name="127.0.0.1",
        server_port=7862,
        share=False,
        show_error=True
    )
