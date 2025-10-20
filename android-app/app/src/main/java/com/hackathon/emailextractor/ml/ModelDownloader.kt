package com.hackathon.emailextractor.ml

import android.content.Context
import android.util.Log
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import java.net.URL

class ModelDownloader(private val context: Context) {
    
    companion object {
        private const val TAG = "ModelDownloader"
        
        // Model files on HuggingFace
        private const val MODEL_BASE_URL = "https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/resolve/main"
        private val MODEL_FILES = listOf(
            "model.safetensors",
            "tokenizer.json",
            "tokenizer.model",
            "config.json",
            "generation_config.json",
            "tokenizer_config.json",
            "special_tokens_map.json"
        )
        
        private const val MODEL_DIR = "tinyllama_model"
    }
    
    fun isModelDownloaded(): Boolean {
        val modelDir = File(context.filesDir, MODEL_DIR)
        if (!modelDir.exists()) return false
        
        // Check if all required files exist
        return MODEL_FILES.all { filename ->
            File(modelDir, filename).exists()
        }
    }
    
    suspend fun downloadModel(
        onProgress: (current: Int, total: Int, currentFile: String) -> Unit
    ): Result<String> = withContext(Dispatchers.IO) {
        try {
            Log.d(TAG, "Starting model download...")
            
            val modelDir = File(context.filesDir, MODEL_DIR)
            if (!modelDir.exists()) {
                modelDir.mkdirs()
            }
            
            MODEL_FILES.forEachIndexed { index, filename ->
                Log.d(TAG, "Downloading $filename (${index + 1}/${MODEL_FILES.size})...")
                onProgress(index, MODEL_FILES.size, filename)
                
                val url = URL("$MODEL_BASE_URL/$filename")
                val outputFile = File(modelDir, filename)
                
                if (outputFile.exists()) {
                    Log.d(TAG, "$filename already exists, skipping")
                    return@forEachIndexed
                }
                
                url.openStream().use { input ->
                    FileOutputStream(outputFile).use { output ->
                        val buffer = ByteArray(8192)
                        var bytesRead: Int
                        while (input.read(buffer).also { bytesRead = it } != -1) {
                            output.write(buffer, 0, bytesRead)
                        }
                    }
                }
                
                Log.d(TAG, "✅ Downloaded $filename (${outputFile.length() / 1024 / 1024} MB)")
            }
            
            onProgress(MODEL_FILES.size, MODEL_FILES.size, "Complete")
            Log.d(TAG, "✅ All model files downloaded successfully!")
            
            Result.success(modelDir.absolutePath)
            
        } catch (e: Exception) {
            Log.e(TAG, "❌ Model download failed: ${e.message}", e)
            Result.failure(e)
        }
    }
    
    fun getModelPath(): String {
        return File(context.filesDir, MODEL_DIR).absolutePath
    }
    
    fun deleteModel() {
        val modelDir = File(context.filesDir, MODEL_DIR)
        if (modelDir.exists()) {
            modelDir.deleteRecursively()
            Log.d(TAG, "Model deleted")
        }
    }
    
    fun getModelSize(): Long {
        val modelDir = File(context.filesDir, MODEL_DIR)
        if (!modelDir.exists()) return 0
        
        var totalSize = 0L
        modelDir.walk().forEach { file ->
            if (file.isFile) {
                totalSize += file.length()
            }
        }
        return totalSize
    }
}

