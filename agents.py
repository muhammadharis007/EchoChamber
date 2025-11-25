import google.generativeai as genai

class Agent:
    def __init__(self, id, name, api_key, system_prompt, pfp_path):
        self.id = id
        self.name = name
        self.pfp = pfp_path
        
        # Configure the model for this specific agent
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            'gemini-2.5-flash', # Or pro, flash is faster/cheaper for demos
            system_instruction=system_prompt
        )
        self.chat_session = self.model.start_chat(history=[])
        
        # Dynamic State Tracking
        self.turns_since_spoken = 0
        self.mention_heat = 0
        self.tag_buff = 0

    def generate_reply(self, global_history, shared_context="", context_window=15):
        """
        shared_context: The massive raw text file content.
        global_history: The immediate conversation history (last 15 msgs).
        """
        
        # Get last N messages of the active simulation
        recent_history = "\n".join(global_history[-context_window:])
        
        # --- THE PROMPT ENGINEERING ---
        # 1. System Prompt (Persona) is already set in self.model
        # 2. We construct the User Message:
        
        prompt = (
            f"--- BACKGROUND CONTEXT & MEMORIES ---\n"
            f"{shared_context}\n\n" # <--- The massive block injects here
            f"--- CURRENT CONVERSATION ---\n"
            f"{recent_history}\n\n"
            f"--- INSTRUCTION ---\n"
            f"You are {self.name}. Based on the Background Context and the Current Conversation, "
            f"generate the next logical response. \n"
            f"CRITICAL: Do not generate a conversation. Generate ONLY the text of your response."
        )
        
        try:
            # We assume the model is Gemini 1.5 (Flash or Pro) which has a huge context window
            response = self.chat_session.send_message(prompt)
            
            # Clean up: Sometimes LLMs add "Name: " at the start despite instructions
            text = response.text.strip()
            if text.startswith(f"{self.name}:"):
                text = text.split(f"{self.name}:", 1)[1].strip()
                
            return text
        except Exception as e:
            print(f"Error generating reply for {self.name}: {e}")
            return "..."


    def reset_state(self):
        """Resets dynamic tracking variables."""
        self.turns_since_spoken = 0
        self.mention_heat = 0
        self.tag_buff = 0
        self.chat_session = self.model.start_chat(history=[])