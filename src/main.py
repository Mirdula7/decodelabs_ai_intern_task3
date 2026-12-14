import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_menu():
    file_path = Path(__file__).resolve().parent.parent / "data" / "menu.json"

    with open(file_path, "r", encoding="utf-8") as file:
        menu = json.load(file)

    return menu


def get_user_preferences():
    print("\n========== FOOD PREFERENCES ==========\n")

    cuisine = input("Preferred Cuisine: ").strip()
    category = input("Preferred Category: ").strip()
    food_type = input("Food Type (Vegetarian/Non-Vegetarian): ").strip()
    taste = input("Preferred Taste: ").strip()
    ingredients = input("Preferred Ingredients: ").strip()
    additional = input("Additional Preferences: ").strip()

    preferences = [
        cuisine,
        category,
        food_type,
        taste,
        ingredients,
        additional
    ]

    user_profile = " ".join(value for value in preferences if value)

    return user_profile


def prepare_food_data(menu):
    food_documents = []

    for food in menu:
        description = " ".join([
            food["name"],
            food["category"],
            food["cuisine"],
            " ".join(food["ingredients"]),
            " ".join(food["taste"]),
            food["type"],
            food["description"]
        ])

        food_documents.append(description)

    return food_documents


def calculate_similarity(user_profile, food_documents):
    documents = food_documents + [user_profile]

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    user_vector = tfidf_matrix[-1]
    food_vectors = tfidf_matrix[:-1]

    similarity_scores = cosine_similarity(
        user_vector,
        food_vectors
    )[0]

    return similarity_scores


def generate_recommendations(menu, similarity_scores):
    recommendations = []

    for index, score in enumerate(similarity_scores):
        recommendations.append({
            "food": menu[index],
            "score": score
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations


def display_recommendations(recommendations, top_n=5):
    print("\n========== RECOMMENDED FOOD ==========\n")

    if not recommendations or recommendations[0]["score"] == 0:
        print("No relevant recommendations found.")
        print("Try entering different food preferences.")
        return

    for index, recommendation in enumerate(recommendations[:top_n], 1):
        food = recommendation["food"]
        score = recommendation["score"]

        print(f"{index}. {food['name']}")
        print(f"   Cuisine: {food['cuisine']}")
        print(f"   Category: {food['category']}")
        print(f"   Type: {food['type']}")
        print(f"   Match Score: {score * 100:.2f}%")
        print(f"   Description: {food['description']}")
        print()


def main():
    print("\n======================================")
    print("       THE FOOD JUNCTION")
    print("       AI FOOD RECOMMENDER")
    print("======================================")

    try:
        menu = load_menu()

        if not menu:
            print("The hotel menu is currently empty.")
            return

        user_profile = get_user_preferences()

        if not user_profile:
            print("\nPlease enter at least one preference.")
            return

        food_documents = prepare_food_data(menu)

        similarity_scores = calculate_similarity(
            user_profile,
            food_documents
        )

        recommendations = generate_recommendations(
            menu,
            similarity_scores
        )

        display_recommendations(recommendations)

    except FileNotFoundError:
        print("\nError: Menu dataset not found.")

    except json.JSONDecodeError:
        print("\nError: Invalid JSON format in menu.json.")

    except (KeyError, TypeError) as error:
        print(f"\nError: Invalid menu data. {error}")


if __name__ == "__main__":
    main()