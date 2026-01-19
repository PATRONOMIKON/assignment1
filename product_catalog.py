from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
print("Sample products:")
for product in products[:5]:
    print(product)

# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    preference = input("Input a preference: ").strip().lower()
    customer_preferences.append(preference)
    
    response = input("Do you want to add another preference? (Y/N): ").upper()

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list

    response = input("Do you want to add another preference? (Y/N): ").upper()
  
# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences_set = set(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    converted_products.append({
        "name": product["name"],
        "tags": set(product["tags"])
    })

# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    """
    Returns the number of matching tags between a product and customer preferences
    """
    return len(product_tags.intersection(customer_tags))

# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    recommendations = []
    
    for product in products:
        matches = count_matches(product["tags"], customer_tags)
        if matches > 0:
            recommendations.append({
                "name": product["name"],
                "matches": matches
            })

recommendations.sort(key=lambda x: x["matches"], reverse=True)
    return recommendations

# TODO: Step 7 - Call your function and print the results
recommended = recommend_products(converted_products, customer_preferences_set)

print("\nRecommended Products:")
for item in recommended:
    print(f"- {item['name']} ({item['matches']} match(es))")

# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?
