# Create a restaurant dictionary
restaurant = {"restaurant_id": 101, 
              "restaurant_name": "Royal Spice",
              "cuisine":"Indian",
              "regional_cuisine": "South Indian",
              "city": "Dallas",
              "state":"TX",
              "zip_code": "75201",
              "rating": 4.5,
              "distance": 2.5,
              "is_open": True,
              "accepts_bookings": True}

print("Restaurant Name:",restaurant["restaurant_name"])
print("City:",restaurant["city"])
print("State:",restaurant["state"])
print("Rating:",restaurant["rating"])

# Store multiple restaurants in a list
restaurants = [
    {
        "restaurant_id": 101, 
        "restaurant_name": "Royal Spice",
        "cuisine":"Indian",
        "regional_cuisine": "South Indian",
        "city": "Dallas",
        "state": "TX",
        "zip_code": "75201",
        "rating": 4.5,
        "distance": 2.5,
        "is_open": True,
        "accepts_bookings": True
    },
    {
        "restaurant_id": 102, 
        "restaurant_name": "Punjab Palace",
        "cuisine":"Indian",
        "regional_cuisine": "North Indian",
        "city": "Houston",
        "state":"TX",
        "zip_code": "77001",
        "rating": 4.2,
        "distance": 3.5,
        "is_open": True,
        "accepts_bookings": False
    },
    {
        "restaurant_id": 103, 
        "restaurant_name": "Biryani House",
        "cuisine":"Indian",
        "regional_cuisine": "Hyderabadi",
        "city": "Dallas",
        "state":"TX",
        "zip_code": "75202",
        "rating": 4.8,
        "distance": 1.2,
        "is_open": False,
        "accepts_bookings": True
    },
    {
        "restaurant_id": 104, 
        "restaurant_name": "Chennai Kitchen",
        "cuisine":"Italian",
        "regional_cuisine": "South Indian",
        "city": "Atlanta",
        "state":"GA",
        "zip_code": "30301",
        "rating": 4.6,
        "distance": 4.0,
        "is_open": True,
        "accepts_bookings": True
    },
    {
        "restaurant_id": 105, 
        "restaurant_name": "Bombay Express",
        "cuisine":"Mexican",
        "regional_cuisine": "Maharashtrian",
        "city": "Seattle",
        "state":"WA",
        "zip_code": "98101",
        "rating": 4.1,
        "distance": 6.5,
        "is_open": False,
        "accepts_bookings": False
    }
]

print(restaurants)
print("First Restaurant:",restaurants[0]["restaurant_name"])
print("Third Restaurant:",restaurants[2]["rating"])
print("Last Restaurant:",restaurants[-1]["city"])
print("Total Restaurants:",len(restaurants))


for restaurant in restaurants:
    print("Restaurant Name:",restaurant["restaurant_name"])
    print("Location:", restaurant["city"], restaurant["state"])
    print("Rating:",restaurant["rating"])
    print("-----------------------------")


# A customer opens our application and wants to find Indian restaurants within five miles of their location. We need to collect city, state radius
customer_city = input("Enter your city: ").strip()
customer_state = input("Enter your state: ").strip().upper()
if not customer_city:
    print("Please enter a city.")
elif not customer_state:
    print("Please enter a state.")
elif len(customer_state) == 2:

search_radius = float(input("Enter search radius in miles: "))

print("Your Search Preferences")
print("--------------------------")
print(f"City:{customer_city}")
print(f"State:{customer_state}")
print(f"Search Radius: {search_radius} miles")

print("Data Types")
print(type(customer_city))
print(type(customer_state))
print(type(search_radius))

# application should display only Indian restaurants, even when the external API returns restaurants from different cuisines.
print("Indian Restaurants")
for restaurant in restaurants:
    if restaurant["cuisine"] == "Indian":
        print("-----------------------")
        print("Restaurant Name: ",restaurant["restaurant_name"])
        print(f"Location: {restaurant["city"]}, {restaurant["state"]}")
        print("Rating: ",restaurant["rating"])


# Filter restaurants by City and State
print("Indian Restaurants within 2.0 miles in Dallas, TX")
for restaurant in restaurants:
    if restaurant["cuisine"] == "Indian" and restaurant["city"] == customer_city and restaurant["state"] == customer_state and restaurant["distance"] <= search_radius:
        print("-----------------------")
        print("Restaurant Name: ",restaurant["restaurant_name"])
        print(f"Location: {restaurant["city"]}, {restaurant["state"]}")
        print("Rating: ",restaurant["rating"])
        print(f"Distance: {restaurant["distance"]} miles")

# searching for restaurants for any number of customers
def search_restaurants(restaurants, customer_city, customer_state, search_radius):
    filtered_restaurants = [] # To store restaurants that satisfy the customer's search requirements.
    for restaurant in restaurants:
        if restaurant["cuisine"] == "Indian" and restaurant["city"] == customer_city and restaurant["state"] == customer_state and restaurant["distance"] <= search_radius:
            filtered_restaurants.append(restaurant)
    return filtered_restaurants

customer_city = input("Enter your city: ")
customer_state = input("Enter your state: ")

try:
    search_radius = float(input("Enter search radius in miles: "))
    
except ValueError:
    print("Please enter a valid number.")

else:
    if search_radius > 0:
        results = search_restaurants(
            restaurants,
            customer_city,
            customer_state,
            search_radius
        )
        print(f"Indian Restaurants within {search_radius} miles in {customer_city}, {customer_state}")


for restaurant in results:
    print("Restaurant Name: ",restaurant["restaurant_name"])
    print(f"Location: {restaurant["city"]}, {restaurant["state"]}")
    print("Rating: ",restaurant["rating"])
    print(f"Distance: {restaurant["distance"]} miles")
    print("-----------------------")
else:
    print("Search radius must be greater than zero.")
