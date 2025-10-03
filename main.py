from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
restaurant_name = "Croc-a-dilly's"
owner_name = "Amber M. Francisco"

# Integer data type
year_since = 2003

# Float data type
tax_rate = 0.08  # 8% tax

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List data type
product_names = ["Crumb-a-bomb", "Alligator Fingers", "Gator Jigglin Fever"]
beverages = ["Bloody Mary", "Mountain Dew", "Sprite"]

# Tuple data type
business_hours = ("9:00 AM", "8:30 PM")

# Dictionary data type
menu = {
    "Crumb-a-bomb": 150.00,
    "Gator Jigglin Fever": 79.99,
    "Alligator Fingers": 50.00,
    "Bloody Mary": 35.00,
    "Mountain Dew": 20.00,
    "Sprite": 20.00
}
# Set data type
common_allergens = {"shrimp", "dairy", "nuts"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Crumb-a-bomb']:.2f}", target="price1")
display(product_names[2], target="prod2")
display(f"₱{menu['Gator Jigglin Fever']:.2f}", target="price2")
display(product_names[1], target="prod3")
display(f"₱{menu['Alligator Fingers']:.2f}", target="price3")

display(beverages[0], target="prod4")
display(f"₱{menu['Bloody Mary']:.2f}", target="price4")
display(beverages[1], target="prod5")
display(f"₱{menu['Mountain Dew']:.2f}", target="price5")
display(beverages[2], target="prod6")
display(f"₱{menu['Sprite']:.2f}", target="price6")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type
display(f"Dine-in Available", target="orderType")