package com.hackathon.emailextractor

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.viewModels
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.hackathon.emailextractor.data.Transaction
import com.hackathon.emailextractor.ui.MainViewModel
import com.hackathon.emailextractor.ui.theme.EmailFinanceExtractorTheme

class MainActivity : ComponentActivity() {
    private val viewModel: MainViewModel by viewModels()
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            EmailFinanceExtractorTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    MainScreen(viewModel)
                }
            }
        }
    }
}

@Composable
fun MainScreen(viewModel: MainViewModel) {
    val uiState by viewModel.uiState.collectAsState()
    
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
    ) {
        // Header
        Text(
            text = "🔒 Email Finance Extractor",
            fontSize = 24.sp,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.padding(bottom = 8.dp)
        )
        
        Text(
            text = "Privacy-First • On-Device AI • ExecuTorch + QNN",
            fontSize = 12.sp,
            color = Color.Gray,
            modifier = Modifier.padding(bottom = 16.dp)
        )
        
        // Model Download UI
        if (uiState.isDownloadingModel) {
            ModelDownloadingUI(uiState.downloadProgress, uiState.downloadStatus)
        } else if (!uiState.isModelLoaded && uiState.downloadStatus.isNotEmpty()) {
            Button(
                onClick = { viewModel.downloadModel() },
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(bottom = 16.dp)
            ) {
                Text("📥 Download AI Model (2GB)")
            }
            Text(
                text = uiState.downloadStatus,
                fontSize = 12.sp,
                color = Color.Gray,
                modifier = Modifier.padding(bottom = 16.dp)
            )
        }
        
        // Status
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(bottom = 16.dp),
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            StatusChip(
                label = if (uiState.isModelLoaded) "✅ Model Loaded" else "⏳ Loading Model...",
                color = if (uiState.isModelLoaded) Color(0xFF4CAF50) else Color(0xFFFF9800)
            )
            
            Surface(
                shape = RoundedCornerShape(16.dp),
                color = Color(0xFF2196F3).copy(alpha = 0.1f),
                modifier = Modifier
                    .padding(4.dp)
                    .clickable { viewModel.showEmailList() }
            ) {
                Text(
                    text = "${uiState.emails.size} Emails 📧",
                    modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp),
                    color = Color(0xFF2196F3),
                    fontSize = 12.sp,
                    fontWeight = FontWeight.Medium
                )
            }
        }
        
        // Process Button
        Button(
            onClick = { viewModel.processEmails() },
            modifier = Modifier
                .fillMaxWidth()
                .height(56.dp),
            enabled = !uiState.isProcessing && uiState.isModelLoaded,
            colors = ButtonDefaults.buttonColors(
                containerColor = Color(0xFF6200EE)
            )
        ) {
            Text(
                text = if (uiState.isProcessing) 
                    "Processing... ${uiState.progress}%" 
                else 
                    "🚀 Classify Emails with On-Device AI",
                fontSize = 16.sp
            )
        }
        
        // Progress Bar
        if (uiState.isProcessing) {
            LinearProgressIndicator(
                progress = uiState.progress / 100f,
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(vertical = 16.dp)
            )
        }
        
        Spacer(modifier = Modifier.height(16.dp))
        
        // Results
        if (uiState.showingEmailList) {
            RawEmailListView(viewModel, uiState.emails)
        } else if (uiState.transactions.isNotEmpty()) {
            if (uiState.selectedCategory == null) {
                CategoryView(viewModel, uiState.transactions)
            } else {
                EmailListView(viewModel, uiState.selectedCategory!!, uiState.transactions)
            }
        }
    }
}

@Composable
fun StatusChip(label: String, color: Color) {
    Surface(
        shape = RoundedCornerShape(16.dp),
        color = color.copy(alpha = 0.1f),
        modifier = Modifier.padding(4.dp)
    ) {
        Text(
            text = label,
            modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp),
            color = color,
            fontSize = 12.sp,
            fontWeight = FontWeight.Medium
        )
    }
}

@Composable
fun CategoryView(viewModel: MainViewModel, transactions: List<Transaction>) {
    val categories = viewModel.getTransactionsByCategory()
    val totalSpending = viewModel.getTotalSpending()
    
    Column {
        Text(
            text = "💰 Total Spending: $${String.format("%.2f", totalSpending)}",
            fontSize = 20.sp,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.padding(bottom = 16.dp)
        )
        
        Text(
            text = "📂 Categories",
            fontSize = 18.sp,
            fontWeight = FontWeight.SemiBold,
            modifier = Modifier.padding(bottom = 8.dp)
        )
        
        LazyColumn {
            items(categories.entries.toList()) { (category, txns) ->
                CategoryCard(
                    category = category,
                    count = txns.size,
                    total = txns.sumOf { it.amount },
                    onClick = { viewModel.selectCategory(category) }
                )
            }
        }
    }
}

@Composable
fun CategoryCard(
    category: String,
    count: Int,
    total: Double,
    onClick: () -> Unit
) {
    Card(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 8.dp)
            .clickable(onClick = onClick),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column {
                Text(
                    text = category,
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Bold
                )
                Text(
                    text = "$count transactions",
                    fontSize = 14.sp,
                    color = Color.Gray
                )
            }
            
            Text(
                text = "$${String.format("%.2f", total)}",
                fontSize = 20.sp,
                fontWeight = FontWeight.Bold,
                color = Color(0xFF6200EE)
            )
        }
    }
}

@Composable
fun EmailListView(viewModel: MainViewModel, category: String, transactions: List<Transaction>) {
    val filteredTransactions = transactions.filter { it.category == category }
    
    Column {
        // Back button
        TextButton(onClick = { viewModel.selectCategory(null) }) {
            Text("← Back to Categories")
        }
        
        Text(
            text = category,
            fontSize = 20.sp,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.padding(bottom = 16.dp)
        )
        
        LazyColumn {
            items(filteredTransactions) { transaction ->
                EmailCard(transaction)
            }
        }
    }
}

@Composable
fun EmailCard(transaction: Transaction) {
    Card(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 8.dp),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Text(
                    text = transaction.merchant,
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Bold
                )
                Text(
                    text = "$${String.format("%.2f", transaction.amount)}",
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color(0xFF6200EE)
                )
            }
            
            Spacer(modifier = Modifier.height(4.dp))
            
            Text(
                text = transaction.category,
                fontSize = 14.sp,
                color = Color.Gray
            )
            
            Text(
                text = transaction.date,
                fontSize = 12.sp,
                color = Color.LightGray
            )
        }
    }
}

@Composable
fun RawEmailListView(viewModel: MainViewModel, emails: List<com.hackathon.emailextractor.data.Email>) {
    Column {
        // Back button
        TextButton(onClick = { viewModel.hideEmailList() }) {
            Text("← Back")
        }
        
        Text(
            text = "📧 All Emails (${emails.size})",
            fontSize = 20.sp,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.padding(bottom = 16.dp)
        )
        
        LazyColumn {
            items(emails) { email ->
                RawEmailCard(email)
            }
        }
    }
}

@Composable
fun ModelDownloadingUI(progress: Int, status: String) {
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 16.dp)
    ) {
        Text(
            text = "📥 Downloading AI Model",
            fontSize = 18.sp,
            fontWeight = FontWeight.Bold
        )
        
        Spacer(modifier = Modifier.height(8.dp))
        
        LinearProgressIndicator(
            progress = { progress / 100f },
            modifier = Modifier.fillMaxWidth()
        )
        
        Spacer(modifier = Modifier.height(4.dp))
        
        Text(
            text = "$status ($progress%)",
            fontSize = 12.sp,
            color = Color.Gray
        )
        
        Spacer(modifier = Modifier.height(8.dp))
        
        Text(
            text = "⚡ This happens once. Future launches will be instant!",
            fontSize = 11.sp,
            color = Color(0xFF6200EE),
            fontStyle = androidx.compose.ui.text.font.FontStyle.Italic
        )
    }
}

@Composable
fun RawEmailCard(email: com.hackathon.emailextractor.data.Email) {
    Card(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 8.dp),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp)
        ) {
            Text(
                text = email.subject,
                fontSize = 16.sp,
                fontWeight = FontWeight.Bold,
                maxLines = 2
            )
            
            Spacer(modifier = Modifier.height(4.dp))
            
            Text(
                text = email.sender,
                fontSize = 12.sp,
                color = Color.Gray
            )
            
            Spacer(modifier = Modifier.height(8.dp))
            
            Text(
                text = email.body.take(150) + if (email.body.length > 150) "..." else "",
                fontSize = 14.sp,
                color = Color.DarkGray,
                maxLines = 3
            )
            
            Spacer(modifier = Modifier.height(4.dp))
            
            Text(
                text = email.timestamp,
                fontSize = 11.sp,
                color = Color.LightGray
            )
        }
    }
}


