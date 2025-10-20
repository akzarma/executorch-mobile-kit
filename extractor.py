"""
Financial Transaction Extractor using TinyLlama
Runs on-device inference to extract structured data from emails
"""

import json
import re
import time
from typing import Dict, Optional
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

class FinancialExtractor:
    def __init__(self, model_path: str = "models"):
        """Initialize the financial transaction extractor"""
        self.model_path = model_path
        self.model = None
        self.tokenizer = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"🔧 Using device: {self.device}")
        
    def load_model(self):
        """Load TinyLlama model for inference"""
        if self.model is not None:
            return
        
        print("📦 Loading TinyLlama model...")
        start = time.time()
        
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_path)
        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_path,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            low_cpu_mem_usage=True
        ).to(self.device)
        
        # Set to eval mode
        self.model.eval()
        
        load_time = time.time() - start
        print(f"✅ Model loaded in {load_time:.2f}s")
    
    def create_extraction_prompt(self, email_subject: str, email_body: str) -> str:
        """Create a structured prompt for transaction extraction"""
        prompt = f"""<|system|>
You are a financial transaction extractor. Extract purchase information from emails.
If the email contains a purchase/transaction, respond with JSON format:
{{"is_purchase": true, "merchant": "Store Name", "amount": 99.99, "currency": "USD", "category": "Category", "date": "2025-10-20"}}

If NOT a purchase (newsletter, notification, etc), respond:
{{"is_purchase": false}}

Categories: Retail, Food & Dining, Transportation, Subscriptions, Entertainment, Groceries, Other
</s>
<|user|>
Subject: {email_subject}

Body: {email_body}
</s>
<|assistant|>
"""
        return prompt
    
    def extract_transaction(self, email_subject: str, email_body: str) -> tuple[Dict, float]:
        """Extract transaction from email using LLM"""
        if self.model is None:
            self.load_model()
        
        prompt = self.create_extraction_prompt(email_subject, email_body)
        
        # Time the inference
        start = time.time()
        
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=150,
                temperature=0.1,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        inference_time = time.time() - start
        
        # Extract just the assistant's response
        if "<|assistant|>" in response:
            response = response.split("<|assistant|>")[-1].strip()
        
        # Parse the JSON response
        transaction = self.parse_llm_response(response, email_subject, email_body)
        
        return transaction, inference_time
    
    def parse_llm_response(self, response: str, email_subject: str, email_body: str) -> Dict:
        """Parse LLM response and fallback to rule-based if needed"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{[^}]+\}', response)
            if json_match:
                data = json.loads(json_match.group())
                if data.get('is_purchase'):
                    return {
                        'merchant': data.get('merchant', 'Unknown'),
                        'amount': float(data.get('amount', 0)),
                        'currency': data.get('currency', 'USD'),
                        'category': data.get('category', 'Other'),
                        'date': data.get('date', '')
                    }
        except:
            pass
        
        # Fallback: Rule-based extraction for demo reliability
        return self.rule_based_extraction(email_subject, email_body)
    
    def rule_based_extraction(self, subject: str, body: str) -> Optional[Dict]:
        """Simple rule-based extraction as fallback"""
        # Check if it's a purchase email
        purchase_keywords = ['order', 'receipt', 'payment', 'subscription', 'invoice', 
                           'charged', 'total', 'purchase', 'bill']
        
        text = (subject + " " + body).lower()
        if not any(keyword in text for keyword in purchase_keywords):
            return None
        
        # Extract merchant from subject or sender
        merchant = "Unknown"
        for company in ['amazon', 'uber', 'starbucks', 'netflix', 'spotify', 'github',
                       'chipotle', 'adobe', 'doordash', 'apple', 'disney', 'target',
                       'costco', 'reddit', 'whole foods']:
            if company in text:
                merchant = company.title()
                break
        
        # Extract amount using regex
        amount = 0.0
        amount_patterns = [
            r'\$(\d+\.\d{2})',
            r'total:?\s*\$?(\d+\.\d{2})',
            r'amount:?\s*\$?(\d+\.\d{2})',
            r'price:?\s*\$?(\d+\.\d{2})'
        ]
        
        for pattern in amount_patterns:
            match = re.search(pattern, body, re.IGNORECASE)
            if match:
                amount = float(match.group(1))
                break
        
        # Categorize
        category = self.categorize_merchant(merchant, text)
        
        # Extract date
        date_match = re.search(r'202\d-\d{2}-\d{2}', body)
        date = date_match.group() if date_match else ""
        
        return {
            'merchant': merchant,
            'amount': amount,
            'currency': 'USD',
            'category': category,
            'date': date
        }
    
    def categorize_merchant(self, merchant: str, text: str) -> str:
        """Categorize transaction based on merchant and context"""
        categories = {
            'Food & Dining': ['starbucks', 'chipotle', 'doordash', 'restaurant', 'food'],
            'Transportation': ['uber', 'lyft', 'taxi'],
            'Subscriptions': ['netflix', 'spotify', 'github', 'adobe', 'disney', 'apple', 'reddit'],
            'Retail': ['amazon', 'target'],
            'Groceries': ['whole foods', 'costco', 'trader'],
            'Entertainment': ['disney', 'netflix', 'spotify']
        }
        
        text_lower = text.lower()
        for category, keywords in categories.items():
            if any(keyword in text_lower for keyword in keywords):
                return category
        
        return 'Other'

    def unload_model(self):
        """Unload model to free memory"""
        if self.model is not None:
            del self.model
            del self.tokenizer
            self.model = None
            self.tokenizer = None
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
            print("🗑️  Model unloaded")


