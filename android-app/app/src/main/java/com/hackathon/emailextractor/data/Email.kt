package com.hackathon.emailextractor.data

data class Email(
    val id: Int,
    val subject: String,
    val body: String,
    val sender: String,
    val timestamp: String
)

data class Transaction(
    val emailId: Int,
    val merchant: String,
    val amount: Double,
    val currency: String,
    val category: String,
    val date: String,
    val isPurchase: Boolean
)

enum class Category {
    RETAIL,
    FOOD_DINING,
    TRANSPORTATION,
    SUBSCRIPTIONS,
    GROCERIES,
    ENTERTAINMENT,
    OTHER,
    NON_PURCHASE
}


