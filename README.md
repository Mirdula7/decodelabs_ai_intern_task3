# 🍽️ AI Food Recommendation System

An AI-powered food recommendation system developed as part of the DecodeLabs Artificial Intelligence Internship (Project 3).

The application recommends food items from a fictional restaurant, **The Food Junction**, based on customer preferences such as cuisine, food category, dietary preference, taste, and ingredients.

It uses **TF-IDF Vectorization** and **Cosine Similarity** to analyze user preferences and rank food items according to their relevance.

---

## 🚀 Features

- **Personalized Recommendations:** Suggests food based on customer preferences.
- **Multiple Preference Inputs:** Accepts cuisine, category, food type, taste, and ingredients.
- **TF-IDF Vectorization:** Converts food descriptions and user preferences into numerical representations.
- **Cosine Similarity:** Calculates similarity between customer preferences and available food items.
- **Recommendation Ranking:** Sorts food items based on their similarity scores.
- **Top-N Recommendations:** Displays the five most relevant food items.
- **JSON Dataset:** Stores restaurant menu information separately from the recommendation engine.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine learning and similarity calculations |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Similarity measurement |
| JSON | Menu dataset storage |

---

## 📂 Project Structure

```text
task_3/
│
├── src/
│   └── main.py
│
├── data/
│   └── menu.json
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd task_3
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Execute the following command from the project root directory:

```bash
python src/main.py
```

---

## 🧠 Recommendation Methodology

The application follows a content-based filtering approach.

### 1. User Input
Collects customer preferences, including cuisine, category, food type, taste, and ingredients.

### 2. Data Processing
Loads the restaurant menu from the JSON dataset and combines food attributes into textual descriptions.

### 3. TF-IDF Vectorization
Converts food descriptions and user preferences into numerical vectors using Term Frequency-Inverse Document Frequency.

### 4. Cosine Similarity
Calculates the similarity between the customer's preference vector and each food item's vector.

### 5. Ranking
Sorts food items in descending order based on their similarity scores.

### 6. Recommendation
Displays the top five matching food items with their details and similarity scores.

---

## 📊 Sample Input

```text
Preferred Cuisine: Indian
Preferred Category: Main Course
Food Type: Non-Vegetarian
Preferred Taste: Spicy
Preferred Ingredients: Chicken, Rice
Additional Preferences: Traditional food
```

## 🍛 Sample Output

```text
========== RECOMMENDED FOOD ==========

1. Chicken Biryani
   Cuisine: Indian
   Category: Main Course
   Match Score: Calculated by the system

2. Mutton Biryani
   Cuisine: Indian
   Category: Main Course
   Match Score: Calculated by the system
```

*Actual recommendations and similarity scores depend on the user's preferences.*

---

## 🎯 Project Objective

The objective of this project is to understand and implement fundamental recommendation