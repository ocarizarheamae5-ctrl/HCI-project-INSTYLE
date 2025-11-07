from django.shortcuts import render, redirect

cart_items = []

def get_products():
    return {
        "MEN": [
            {"name": "Barong Tagalog Classic", "image": "boards/img/barong_tagalog_classic.jpg", "price": 2800},
            {"name": "Modern Barong", "image": "boards/img/modern_barong.jpg", "price": 3000},
            {"name": "Embroidered Barong", "image": "boards/img/embroidered_barong.jpg", "price": 3200},
            {"name": "Short-Sleeve Barong", "image": "boards/img/short_sleeve_barong.jpg", "price": 2500},
            {"name": "Formal Barong", "image": "boards/img/formal_barong.jpg", "price": 3500},
        ],

        "WOMEN": [
            {"name": "Filipiniana Gown", "image": "boards/img/filipiniana_gown.jpg", "price": 3500},
            {"name": "Maria Clara Dress", "image": "boards/img/maria_clara_dress.jpg", "price": 3000},
            {"name": "Modern Filipiniana", "image": "boards/img/modern_filipiniana.jpg", "price": 3200},
            {"name": "Terno Gown", "image": "boards/img/terno_gown.jpg", "price": 3200},
            {"name": "Traditional Gown", "image": "boards/img/traditional_gown.jpg", "price": 3200},
        ],

        "KIDS": [
            {"name": "Kids Barong", "image": "boards/img/kids_barong.jpg", "price": 1500},
            {"name": "Kids Filipiniana", "image": "boards/img/kids_filipiniana.jpg", "price": 1600},
            {"name": "Mini Terno", "image": "boards/img/mini_terno.jpg", "price": 1800},
            {"name": "Kids Formal", "image": "boards/img/kids_formal.jpg", "price": 1800},
            {"name": "Kids Barot Saya", "image": "boards/img/kids_barot_saya.jpg", "price": 1800},
        ],
    }

def home_redirect(request):
    return redirect('login')

def login_view(request):
    if request.method == "POST":
    
        return redirect('shop')  
    return render(request, "boards/login.html")

def shop_view(request):
    PRODUCT_DATA = get_products()

    products = []
    for category, items in PRODUCT_DATA.items():
        for item in items:
            item_copy = item.copy()
            item_copy["category"] = category   
            products.append(item_copy)

    return render(request, "boards/shop.html", {"products": products})

def home(request):
    return render(request, 'boards/home.html')

def men_view(request):
    products = [
        {"name": "Barong Tagalog Classic", "image": "boards/img/barong_tagalog_classic.jpg"},
        {"name": "Modern Barong", "image": "boards/img/modern_barong.jpg"},
        {"name": "Embroidered Barong", "image": "boards/img/embroidered_barong.jpg"},
        {"name": "Short-Sleeve Barong", "image": "boards/img/short_sleeve_barong.jpg"},
        {"name": "Formal Barong", "image": "boards/img/formal_barong.jpg"},
    ]
    return render(request, "boards/category.html", {"category": "MEN", "products": products})

def women_view(request):
    products = [
        {"name": "Filipiniana Gown", "image": "boards/img/filipiniana_gown.jpg"},
        {"name": "Maria Clara Dress", "image": "boards/img/maria_clara_dress.jpg"},
        {"name": "Modern Filipiniana", "image": "boards/img/modern_filipiniana.jpg"},
        {"name": "Terno Gown", "image": "boards/img/terno_gown.jpg"},
        {"name": "Traditional Gown", "image": "boards/img/traditional_gown.jpg"},
    ]
    return render(request, "boards/category.html", {"category": "WOMEN", "products": products})

def kids_view(request):
    products = [
        {"name": "Kids Barong", "image": "boards/img/kids_barong.jpg"},
        {"name": "Kids Filipiniana", "image": "boards/img/kids_filipiniana.jpg"},
        {"name": "Mini Terno", "image": "boards/img/mini_terno.jpg"},
        {"name": "Kids Formal", "image": "boards/img/kids_formal.jpg"},
        {"name": "Kids Barot Saya", "image": "boards/img/kids_barot_saya.jpg"},
    ]
    return render(request, "boards/category.html", {"category": "KIDS", "products": products})


def product_detail(request, category, product_name):
    PRODUCT_DATA = {
        "MEN": [
            {"name": "Barong Tagalog Classic", "image": "boards/img/barong_tagalog_classic.jpg", "price": 2800, "description": "Classic embroidered barong made from fine piña fabric."},
            {"name": "Modern Barong", "image": "boards/img/modern_barong.jpg", "price": 3000, "description": "Modern-cut barong with detailed hand-stitching."},
            {"name": "Embroidered Barong", "image": "boards/img/embroidered_barong.jpg", "price": 3200, "description": "Detailed embroidery barong."},
            {"name": "Short-Sleeve Barong", "image": "boards/img/short_sleeve_barong.jpg", "price": 2500, "description": "Casual short-sleeve barong for events."},
            {"name": "Formal Barong", "image": "boards/img/formal_barong.jpg", "price": 3500, "description": "Traditional formal wear for men."},
        ],
        "WOMEN": [
        {"name": "Filipiniana Gown", "image": "boards/img/filipiniana_gown.jpg", "price": 3500, "description": "Elegant Filipiniana gown with butterfly sleeves."},
        {"name": "Maria Clara Dress", "image": "boards/img/maria_clara_dress.jpg", "price": 3000, "description": "Modern gown inspired by traditional design."},
        {"name": "Modern Filipiniana", "image": "boards/img/modern_filipiniana.jpg", "price": 3200, "description": "Red gown with detailed embroidery."},
        {"name": "Terno Gown", "image": "boards/img/terno_gown.jpg", "price": 3200, "description": "Elegant Terno Gown perfect for formal events."},
        {"name": "Traditional Gown", "image": "boards/img/traditional_gown.jpg", "price": 3200, "description": "Traditional Filipino gown with intricate patterns."},
        ],
        "KIDS": [
            {"name": "Kids Barong", "image": "boards/img/kids_barong.jpg", "price": 1500, "description": "Adorable kid’s Barong outfit."},
            {"name": "Kids Filipiniana", "image": "boards/img/kids_filipiniana.jpg", "price": 1600, "description": "Beautiful Filipiniana for kids."},
            {"name": "Mini Terno", "image": "boards/img/mini_terno.jpg", "price": 1800, "description": "Perfect for special events."},
            {"name": "Kids Formal", "image": "boards/img/kids_formal.jpg", "price": 1800, "description": "PFormal attire designed especially for children."},
            {"name": "Kids Barot Saya", "image": "boards/img/kids_barot_saya.jpg", "price": 1800, "description": "Adorable Baro’t Saya outfit perfect for school events and fiestas."},
        ],
        
    }

    product = next((item for item in PRODUCT_DATA.get(category, []) if item["name"] == product_name), None)
    if not product:
        return redirect('shop')

    if request.method == "POST":
        if "add_to_cart" in request.POST:
            cart = request.session.get("cart", [])
            cart.append(product)
            request.session["cart"] = cart
            return redirect("cart")

        elif "buy_now" in request.POST:
            request.session["buy_now_item"] = product
            return redirect("checkout")

    return render(request, "boards/product_detail.html", {"product": product, "category": category})

cart_items = []

def add_to_cart(request, category, product_name):
    global cart_items
    PRODUCT_DATA = get_products()
    items = PRODUCT_DATA.get(category, [])
    product = next((p for p in items if p["name"] == product_name), None)

    if product:
        price_display = f"₱{product['price']:,}"

        to_add = {
            "category": category,
            "name": product["name"],
            "price": price_display,
            "image": product["image"],
        }

        if not any(x["name"] == product_name and x["category"] == category for x in cart_items):
            cart_items.append(to_add)

        return redirect("cart")

    return redirect("shop")


def cart(request):
    global cart_items
    context = {"cart_items": cart_items, "cart_empty": not cart_items}
    return render(request, "boards/cart.html", context)


def checkout_view(request, product_name):
    PRODUCT_DATA = get_products()

    # find product in ALL categories
    product = None
    for category, items in PRODUCT_DATA.items():
        for item in items:
            if item["name"] == product_name:
                product = item
                break

    return render(request, "boards/checkout.html", {"product": product})

def about(request):
    return render(request, 'boards/about.html')

def contact(request):
    return render(request, 'boards/contact.html')

def thank_you(request):
    return render(request, 'boards/thank_you.html')

