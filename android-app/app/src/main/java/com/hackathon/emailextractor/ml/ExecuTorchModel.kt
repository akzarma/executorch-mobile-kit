package com.hackathon.emailextractor.ml

import android.content.Context
import android.util.Log
import com.hackathon.emailextractor.data.Email
import com.hackathon.emailextractor.data.Transaction
import java.io.File
import java.io.FileOutputStream
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

class ExecuTorchModel(private val context: Context) {
    
    private var isModelLoaded = false
    private val llama = TinyLlamaInference(context)
    
    companion object {
        private const val TAG = "ExecuTorchModel"
        private const val MODEL_NAME = "tinyllama_qnn.pte"
    }
    
    suspend fun loadModel(): Boolean = withContext(Dispatchers.IO) {
        try {
            Log.d(TAG, "Loading TinyLlama model...")
            
            isModelLoaded = llama.initialize()
            
            if (isModelLoaded) {
                Log.d(TAG, "✅ TinyLlama loaded successfully!")
            } else {
                Log.e(TAG, "❌ Failed to load TinyLlama")
            }
            
            isModelLoaded
        } catch (e: Exception) {
            Log.e(TAG, "❌ Failed to load model: ${e.message}", e)
            isModelLoaded = false
            false
        }
    }
    
    suspend fun extractTransaction(email: Email): Transaction = withContext(Dispatchers.IO) {
        if (!isModelLoaded) {
            Log.w(TAG, "Model not loaded, using fallback extraction")
            return@withContext fallbackExtraction(email)
        }
        
        try {
            Log.d(TAG, "Processing email with TinyLlama: ${email.subject}")
            
            // Use TinyLlama for classification
            val transaction = llama.classifyEmail(email)
            
            transaction ?: fallbackExtraction(email)
            
        } catch (e: Exception) {
            Log.e(TAG, "Extraction failed: ${e.message}", e)
            fallbackExtraction(email)
        }
    }
    
    private fun createExtractionPrompt(email: Email): String {
        return """<|system|>
You are a financial transaction extractor. Extract purchase information from emails.
If the email contains a purchase/transaction, respond with JSON format:
{"is_purchase": true, "merchant": "Store Name", "amount": 99.99, "currency": "USD", "category": "Category", "date": "2025-10-20"}

If NOT a purchase, respond:
{"is_purchase": false}

Categories: Retail, Food & Dining, Transportation, Subscriptions, Groceries, Entertainment, Other
</s>
<|user|>
Subject: ${email.subject}

Body: ${email.body}
</s>
<|assistant|>
"""
    }
    
    private fun fallbackExtraction(email: Email): Transaction {
        val text = "${email.subject} ${email.body}".lowercase()
        
        // Check if it's a purchase
        val purchaseKeywords = listOf(
            "order", "receipt", "payment", "subscription", 
            "invoice", "charged", "total", "purchase", "bill"
        )
        
        val isPurchase = purchaseKeywords.any { text.contains(it) }
        
        if (!isPurchase) {
            return Transaction(
                emailId = email.id,
                merchant = "",
                amount = 0.0,
                currency = "USD",
                category = "Non-Purchase",
                date = email.timestamp,
                isPurchase = false
            )
        }
        
        // Extract merchant
        val merchants = mapOf(
            "amazon" to "Amazon",
            "uber" to "Uber",
            "starbucks" to "Starbucks",
            "netflix" to "Netflix",
            "spotify" to "Spotify",
            "github" to "GitHub",
            "chipotle" to "Chipotle",
            "adobe" to "Adobe",
            "doordash" to "DoorDash",
            "apple" to "Apple",
            "icloud" to "Apple iCloud",
            "disney" to "Disney+",
            "target" to "Target",
            "costco" to "Costco",
            "reddit" to "Reddit",
            "whole foods" to "Whole Foods"
        )
        
        var merchant = "Unknown"
        for ((key, value) in merchants) {
            if (text.contains(key)) {
                merchant = value
                break
            }
        }
        
        // Extract amount
        val amountRegex = """\$?(\d+\.\d{2})""".toRegex()
        val amountMatch = amountRegex.find(email.body)
        val amount = amountMatch?.groupValues?.get(1)?.toDoubleOrNull() ?: 0.0
        
        // Categorize
        val category = categorize(text)
        
        return Transaction(
            emailId = email.id,
            merchant = merchant,
            amount = amount,
            currency = "USD",
            category = category,
            date = email.timestamp,
            isPurchase = true
        )
    }
    
    private fun categorize(text: String): String {
        return when {
            text.contains("starbucks") || text.contains("chipotle") || 
            text.contains("doordash") || text.contains("restaurant") -> "Food & Dining"
            text.contains("uber") || text.contains("lyft") -> "Transportation"
            text.contains("netflix") || text.contains("spotify") || 
            text.contains("github") || text.contains("adobe") || 
            text.contains("disney") || text.contains("reddit") -> "Subscriptions"
            text.contains("amazon") || text.contains("target") -> "Retail"
            text.contains("whole foods") || text.contains("costco") -> "Groceries"
            else -> "Other"
        }
    }
    
    fun unloadModel() {
        llama.unload()
        isModelLoaded = false
        Log.d(TAG, "Model unloaded")
    }
}

