package com.hackathon.emailextractor.ui

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.hackathon.emailextractor.data.Email
import com.hackathon.emailextractor.data.Transaction
import com.hackathon.emailextractor.ml.ExecuTorchModel
import com.google.gson.Gson
import com.google.gson.reflect.TypeToken
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

data class UiState(
    val emails: List<Email> = emptyList(),
    val transactions: List<Transaction> = emptyList(),
    val isProcessing: Boolean = false,
    val isModelLoaded: Boolean = false,
    val isDownloadingModel: Boolean = false,
    val downloadProgress: Int = 0,
    val downloadStatus: String = "",
    val progress: Int = 0,
    val selectedCategory: String? = null,
    val showingEmailList: Boolean = false
)

class MainViewModel(application: Application) : AndroidViewModel(application) {
    
    private val _uiState = MutableStateFlow(UiState())
    val uiState: StateFlow<UiState> = _uiState.asStateFlow()
    
    private val model = ExecuTorchModel(application)
    private val modelDownloader = com.hackathon.emailextractor.ml.ModelDownloader(application)
    
    init {
        loadMockEmails()
        checkAndLoadModel()
    }
    
    private fun checkAndLoadModel() {
        viewModelScope.launch {
            if (modelDownloader.isModelDownloaded()) {
                loadModel()
            } else {
                // Model not downloaded, wait for user to trigger download
                _uiState.value = _uiState.value.copy(
                    isModelLoaded = false,
                    downloadStatus = "Model not downloaded. Tap to download."
                )
            }
        }
    }
    
    fun downloadModel() {
        viewModelScope.launch {
            _uiState.value = _uiState.value.copy(
                isDownloadingModel = true,
                downloadProgress = 0,
                downloadStatus = "Starting download..."
            )
            
            val result = modelDownloader.downloadModel { current, total, filename ->
                val progress = (current * 100) / total
                _uiState.value = _uiState.value.copy(
                    downloadProgress = progress,
                    downloadStatus = "Downloading $filename ($current/$total)"
                )
            }
            
            result.fold(
                onSuccess = {
                    _uiState.value = _uiState.value.copy(
                        isDownloadingModel = false,
                        downloadStatus = "Download complete! Loading model..."
                    )
                    loadModel()
                },
                onFailure = { error ->
                    _uiState.value = _uiState.value.copy(
                        isDownloadingModel = false,
                        downloadStatus = "Download failed: ${error.message}"
                    )
                }
            )
        }
    }
    
    private fun loadMockEmails() {
        viewModelScope.launch {
            try {
                val json = getApplication<Application>().assets
                    .open("mock_emails.json")
                    .bufferedReader()
                    .use { it.readText() }
                
                val emailType = object : TypeToken<List<Email>>() {}.type
                val emails = Gson().fromJson<List<Email>>(json, emailType)
                
                _uiState.value = _uiState.value.copy(emails = emails)
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }
    
    private fun loadModel() {
        viewModelScope.launch {
            val success = model.loadModel()
            _uiState.value = _uiState.value.copy(isModelLoaded = success)
        }
    }
    
    fun processEmails() {
        viewModelScope.launch {
            _uiState.value = _uiState.value.copy(
                isProcessing = true,
                progress = 0,
                transactions = emptyList()
            )
            
            val emails = _uiState.value.emails
            val transactions = mutableListOf<Transaction>()
            
            emails.forEachIndexed { index, email ->
                val transaction = model.extractTransaction(email)
                transactions.add(transaction)
                
                val progress = ((index + 1) * 100) / emails.size
                _uiState.value = _uiState.value.copy(
                    progress = progress,
                    transactions = transactions.toList()
                )
            }
            
            _uiState.value = _uiState.value.copy(isProcessing = false, progress = 100)
        }
    }
    
    fun selectCategory(category: String?) {
        _uiState.value = _uiState.value.copy(selectedCategory = category, showingEmailList = false)
    }
    
    fun showEmailList() {
        _uiState.value = _uiState.value.copy(showingEmailList = true, selectedCategory = null)
    }
    
    fun hideEmailList() {
        _uiState.value = _uiState.value.copy(showingEmailList = false)
    }
    
    fun getTransactionsByCategory(): Map<String, List<Transaction>> {
        return _uiState.value.transactions
            .filter { it.isPurchase }
            .groupBy { it.category }
    }
    
    fun getCategoryTotal(category: String): Double {
        return _uiState.value.transactions
            .filter { it.category == category }
            .sumOf { it.amount }
    }
    
    fun getTotalSpending(): Double {
        return _uiState.value.transactions
            .filter { it.isPurchase }
            .sumOf { it.amount }
    }
    
    override fun onCleared() {
        super.onCleared()
        model.unloadModel()
    }
}


