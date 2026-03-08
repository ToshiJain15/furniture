import os

def fix_all_templates():
    templates = {
        'c:/Users/jaint/OneDrive/Projects/furniture/templates/home.html': """{% extends 'base.html' %}
{% load static %}

{% block content %}
<section class="hero">
    <div class="hero-content">
        <span class="hero-sub">EST. 2021 — JODHPUR</span>
        <h1>The Art of Living <span class="serif" style="display: block; font-style: italic; font-size: 0.8em; margin-top: 10px;">Redefined</span></h1>
        <a href="#collections" class="btn-luxury clickable">Discover the Collection</a>
    </div>
</section>

<section id="collections" class="section">
    <div class="section-title-wrap">
        <span class="luxury-subtitle">Curated Creations</span>
        <h2 class="luxury-title">Timeless Masterpieces</h2>
        <div style="width: 60px; height: 1px; background: var(--accent-gold); margin: 2rem auto;"></div>
    </div>

    <div class="grid-luxury">
        {% for product in featured_products %}
        <div class="card-luxury">
            <div class="card-media">
                {% if product.image %}<img src="{{ product.image.url }}" alt="{{ product.name }}">{% else %}<img src="{% static 'images/placeholder.jpg' %}" alt="{{ product.name }}">{% endif %}
                <div class="card-overlay">
                    <a href="{% url 'furniture:product_detail' product.slug %}" class="btn-luxury" style="padding: 0.8rem 2rem;">Explore</a>
                </div>
            </div>
            <div class="card-content">
                <span class="card-cat">{{ product.category.name }}</span>
                <h3>{{ product.name }}</h3>
                <span class="card-price">{% if product.price %}₹{{ product.price }}{% else %}Price on Request{% endif %}</span>
            </div>
        </div>
        {% empty %}
        <p style="grid-column: 1/-1; text-align: center; color: var(--text-muted); letter-spacing: 2px; text-transform: uppercase;">Awaiting the next masterpiece.</p>
        {% endfor %}
    </div>
</section>

<section class="section" style="background: var(--bg-secondary); border-top: 1px solid var(--border-luxury); border-bottom: 1px solid var(--border-luxury);">
    <div class="luxury-container">
        <div class="split-section">
            <div class="split-media">
                <img src="{% if featured_products.0 %}{{ featured_products.0.image.url }}{% else %}{% static 'images/placeholder.jpg' %}{% endif %}" alt="Luxury Detail">
            </div>
            <div class="split-content" style="padding-left: 5%;">
                <span class="luxury-subtitle">The Heritage</span>
                <h2 class="luxury-title" style="font-size: 3rem; margin: 1rem 0;">Handcrafted in Jodhpur</h2>
                <p style="color: var(--text-muted); margin-bottom: 2.5rem; line-height: 2;">Every piece is a testament to the rich heritage of Mandore Industrial Area. We blend generational craftsmanship with forward-thinking ergonomics to deliver furniture that transcends time.</p>
                <a href="{% url 'furniture:about' %}" class="btn-luxury">Explore the Legacy</a>
            </div>
        </div>
    </div>
</section>

<section class="section">
    <div class="section-title-wrap">
        <span class="luxury-subtitle">Bespoke Experience</span>
        <h2 class="luxury-title">By Category</h2>
    </div>
    <div class="grid-luxury" style="grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));">
        {% for category in categories %}
        <a href="{% url 'furniture:product_detail' category.slug %}" class="card-luxury clickable" style="padding: 4rem 2rem; text-align: center; border: 1px solid var(--border-luxury);">
            <h3 style="font-size: 1.8rem; letter-spacing: 2px;">{{ category.name }}</h3>
            <span class="luxury-subtitle" style="margin-top: 1rem; display: block; letter-spacing: 1px;">Explore Collections</span>
        </a>
        {% endfor %}
    </div>
</section>
{% endblock %}""",
        'c:/Users/jaint/OneDrive/Projects/furniture/templates/products.html': """{% extends 'base.html' %}
{% load static %}

{% block content %}
<section class="section" style="margin-top: 80px;">
    <div class="section-title-wrap">
        <span class="luxury-subtitle">Bespoke Collection</span>
        <h1 class="luxury-title">{% if category %}{{ category.name }}{% else %}Our Collection{% endif %}</h1>
        <div style="width: 40px; height: 1px; background: var(--accent-gold); margin: 2rem auto;"></div>
        
        <div style="margin-top: 3rem; display: flex; gap: 2rem; justify-content: center; flex-wrap: wrap;">
            <a href="{% url 'furniture:product_list' %}" class="clickable" style="font-size: 0.8rem; letter-spacing: 2px; text-transform: uppercase; color: {% if not category %}var(--accent-gold){% else %}var(--text-muted){% endif %};">All</a>
            {% for cat in categories %}
            <a href="{% url 'furniture:product_detail' cat.slug %}" class="clickable" style="font-size: 0.8rem; letter-spacing: 2px; text-transform: uppercase; color: {% if category == cat %}var(--accent-gold){% else %}var(--text-muted){% endif %};">{{ cat.name }}</a>
            {% endfor %}
        </div>
    </div>

    <div class="grid-luxury">
        {% for product in products %}
        <div class="card-luxury">
            <div class="card-media">
                {% if product.image %}<img src="{{ product.image.url }}" alt="{{ product.name }}">{% else %}<img src="{% static 'images/placeholder.jpg' %}" alt="{{ product.name }}">{% endif %}
                <div class="card-overlay">
                    <a href="{% url 'furniture:product_detail' product.slug %}" class="btn-luxury">View Details</a>
                </div>
            </div>
            <div class="card-content">
                <span class="card-cat">{{ product.category.name }}</span>
                <h3>{{ product.name }}</h3>
                <span class="card-price">{% if product.price %}₹{{ product.price }}{% else %}Price on Request{% endif %}</span>
                
                {% if product.price %}
                <form action="{% url 'furniture:add_to_cart' product.id %}" method="post" style="margin-top: 1.5rem;">
                    {% csrf_token %}
                    <button type="submit" class="clickable" style="background: transparent; border: none; font-size: 0.75rem; letter-spacing: 2px; text-transform: uppercase; color: var(--accent-gold); border-bottom: 1px solid transparent;">Add to Collection +</button>
                </form>
                {% endif %}
            </div>
        </div>
        {% empty %}
        <p style="grid-column: 1/-1; text-align: center; color: var(--text-muted); letter-spacing: 2px; text-transform: uppercase;">The collection is currently evolving.</p>
        {% endfor %}
    </div>
</section>
{% endblock %}""",
        'c:/Users/jaint/OneDrive/Projects/furniture/templates/product_detail.html': """{% extends 'base.html' %}
{% load static %}

{% block content %}
<section class="section" style="margin-top: 100px;">
    <div class="luxury-container">
        <div class="split-section" style="align-items: flex-start;">
            <div class="split-media" style="height: 700px; position: sticky; top: 120px;">
                {% if product.image %}<img src="{{ product.image.url }}" alt="{{ product.name }}">{% else %}<img src="{% static 'images/placeholder.jpg' %}" alt="{{ product.name }}">{% endif %}
            </div>
            <div class="split-content" style="padding-left: 5%;">
                <span class="luxury-subtitle">{{ product.category.name }}</span>
                <h1 class="luxury-title" style="font-size: 4.5rem; margin: 1.5rem 0;">{{ product.name }}</h1>
                <p class="card-price" style="font-size: 2.22rem; margin-bottom: 3rem; color: var(--accent-gold);">{% if product.price %}₹{{ product.price }}{% else %}Price on Request{% endif %}</p>
                
                <div style="margin-bottom: 4rem;">
                    <h4 class="luxury-subtitle" style="margin-bottom: 1rem; color: var(--text-pure);">The Narrative</h4>
                    <p style="color: var(--text-muted); line-height: 2.2; font-size: 1.05rem;">{{ product.description }}</p>
                </div>

                {% if features_list %}
                <div style="margin-bottom: 4rem;">
                    <h4 class="luxury-subtitle" style="margin-bottom: 1.5rem; color: var(--text-pure);">Specifications</h4>
                    <ul style="list-style: none;">
                        {% for feature in features_list %}
                        <li style="margin-bottom: 1.2rem; color: var(--text-muted); display: flex; align-items: center; border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 0.8rem;">
                            <span style="width: 8px; height: 1px; background: var(--accent-gold); margin-right: 1.5rem;"></span>
                            {{ feature }}
                        </li>
                        {% endfor %}
                    </ul>
                </div>
                {% endif %}

                <div style="display: flex; gap: 2rem; align-items: center;">
                    {% if product.price %}
                    <form action="{% url 'furniture:add_to_cart' product.id %}" method="post">
                        {% csrf_token %}
                        <button type="submit" class="btn-luxury" style="padding: 1.5rem 4rem;">Add to Collection</button>
                    </form>
                    {% else %}
                    <a href="{% url 'furniture:contact' %}" class="btn-luxury" style="padding: 1.5rem 4rem;">Request Price</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
</section>

{% if related_products %}
<section class="section" style="border-top: 1px solid var(--border-luxury);">
    <div class="section-title-wrap">
        <span class="luxury-subtitle">Complementary Creations</span>
        <h2 class="luxury-title">Curated Pairings</h2>
    </div>
    <div class="grid-luxury">
        {% for related in related_products %}
        <div class="card-luxury">
            <div class="card-media" style="height: 350px;">
                {% if related.image %}<img src="{{ related.image.url }}" alt="{{ related.name }}">{% else %}<img src="{% static 'images/placeholder.jpg' %}" alt="{{ related.name }}">{% endif %}
                <div class="card-overlay">
                    <a href="{% url 'furniture:product_detail' related.slug %}" class="btn-luxury">Explore</a>
                </div>
            </div>
            <div class="card-content">
                <span class="card-cat">{{ related.category.name }}</span>
                <h3>{{ related.name }}</h3>
                <span class="card-price">{% if related.price %}₹{{ related.price }}{% else %}Price on Request{% endif %}</span>
            </div>
        </div>
        {% endfor %}
    </div>
</section>
{% endif %}
{% endblock %}""",
        'c:/Users/jaint/OneDrive/Projects/furniture/templates/checkout.html': """{% extends 'base.html' %}
{% load static %}

{% block content %}
<section class="section" style="margin-top: 100px;">
    <div class="luxury-container">
        <div class="section-title-wrap">
            <span class="luxury-subtitle">Secure Checkout</span>
            <h1 class="luxury-title">Final Details</h1>
            <div style="width: 40px; height: 1px; background: var(--accent-gold); margin: 2rem auto;"></div>
        </div>

        <div class="split-section" style="align-items: flex-start;">
            <div class="split-content" style="background: var(--bg-secondary); padding: 4rem; border: 1px solid var(--border-luxury);">
                <form action="{% url 'furniture:checkout' %}" method="post">
                    {% csrf_token %}
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; margin-bottom: 2rem;">
                        <div>
                            <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">First Name</label>
                            <input type="text" name="first_name" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                        </div>
                        <div>
                            <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">Last Name</label>
                            <input type="text" name="last_name" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                        </div>
                    </div>
                    <div style="margin-bottom: 2rem;">
                        <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">Email Address</label>
                        <input type="email" name="email" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                    </div>
                    <div style="margin-bottom: 2rem;">
                        <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">Delivery Address</label>
                        <input type="text" name="address" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                    </div>
                    <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 2rem; margin-bottom: 3rem;">
                        <div>
                            <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">City</label>
                            <input type="text" name="city" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                        </div>
                        <div>
                            <label class="luxury-subtitle" style="font-size: 0.7rem; margin-bottom: 0.8rem; display: block;">Postal Code</label>
                            <input type="text" name="postal_code" required style="width: 100%; padding: 1rem; background: transparent; border: 1px solid var(--border-luxury); color: #fff; font-family: 'Inter';">
                        </div>
                    </div>
                    <button type="submit" class="btn-luxury clickable" style="width: 100%; border-color: var(--accent-gold); padding: 1.5rem;">Proceed to Payment</button>
                </form>
            </div>

            <div class="split-content" style="padding-left: 5%;">
                <div style="background: var(--bg-secondary); padding: 3rem; border: 1px solid var(--border-luxury); position: sticky; top: 120px;">
                    <h3 class="serif" style="font-size: 1.8rem; margin-bottom: 2rem;">Summary</h3>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 1.5rem; color: var(--text-muted);">
                        <span>Subtotal</span>
                        <span>₹{{ total_price }}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 2.5rem; color: var(--text-muted);">
                        <span>Shipping</span>
                        <span style="color: var(--accent-gold);">Complimentary</span>
                    </div>
                    <div style="border-top: 1px solid var(--border-luxury); padding-top: 2rem; display: flex; justify-content: space-between; align-items: flex-end;">
                        <span class="luxury-subtitle">Total Investment</span>
                        <span style="font-size: 2rem; color: var(--accent-gold); font-family: 'Playfair Display';">₹{{ total_price }}</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}""",
        'c:/Users/jaint/OneDrive/Projects/furniture/templates/base.html': """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}GURU CHAIRS | Ultra Luxury Furniture{% endblock %}</title>
    <meta name="description" content="Discover the pinnacle of furniture craftsmanship with Guru Chairs. Bespoke office, cafe, and home luxury.">
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/styles.css' %}">
    {% block extra_head %}{% endblock %}
</head>
<body>
    <header id="main-header">
        <a href="{% url 'furniture:home' %}" class="logo">Guru Chairs</a>
        <nav>
            <ul>
                <li><a href="{% url 'furniture:home' %}">Home</a></li>
                <li><a href="{% url 'furniture:product_list' %}">Collections</a></li>
                <li><a href="{% url 'furniture:about' %}">Our Legacy</a></li>
                <li><a href="{% url 'furniture:contact' %}">Contact</a></li>
            </ul>
        </nav>
        <div class="nav-actions">
            <a href="{% url 'furniture:cart_detail' %}" class="cart-icon clickable">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M6 2L3 6V20C3 20.5304 3.21071 21.0391 3.58579 21.4142C3.96086 21.7893 4.46957 22 5 22H19C19.5304 22 20.0391 21.7893 20.4142 21.4142C20.7893 21.0391 21 20.5304 21 20V6L18 2H6Z" />
                    <path d="M3 6H21" /><path d="M16 10C16 11.0609 15.5786 12.0783 14.8284 12.8284C14.0783 13.5786 13.0609 14 12 14C10.9391 14 9.92172 13.5786 9.17157 12.8284C8.42143 12.0783 8 11.0609 8 10" />
                </svg>
                <span class="cart-count">{{ cart_count }}</span>
            </a>
            <a href="{% url 'furniture:contact' %}" class="btn-luxury clickable" style="padding: 0.6rem 1.5rem; font-size: 0.7rem;">Inquire</a>
        </div>
    </header>

    <main>{% block content %}{% endblock %}</main>

    <footer>
        <div class="footer-main">
            <div class="footer-info">
                <h3 class="logo" style="margin-bottom: 1.5rem;">Guru Chairs</h3>
                <p style="color: var(--text-muted); font-size: 0.9rem; max-width: 300px;">Defined by excellence, driven by heritage. Crafting the finest furniture in Jodhpur since 2021.</p>
            </div>
            <div class="footer-links">
                <h4>Collections</h4>
                <ul>
                    <li><a href="{% url 'furniture:product_detail' 'office-chairs' %}">Office Chairs</a></li>
                    <li><a href="{% url 'furniture:product_detail' 'sofa-sets' %}">Sofa Sets</a></li>
                    <li><a href="{% url 'furniture:product_detail' 'cafe-restaurant' %}">Cafe & Restaurant</a></li>
                </ul>
            </div>
            <div class="footer-links">
                <h4>Company</h4>
                <ul>
                    <li><a href="{% url 'furniture:about' %}">Our Legacy</a></li>
                    <li><a href="{% url 'furniture:contact' %}">Visit Us</a></li>
                    <li><a href="{% url 'furniture:contact' %}">Inquiry</a></li>
                </ul>
            </div>
            <div class="footer-links">
                <h4>Location</h4>
                <ul><li>H-194, RIICO, Mandore</li><li>Jodhpur, Rajasthan</li><li>India, 342027</li></ul>
            </div>
        </div>
        <div class="footer-bottom"><p>&copy; 2026 GURU CHAIRS. ALL RIGHTS RESERVED. CRAFTED BY ANTIGRAVITY.</p></div>
    </footer>

    <script>
        window.addEventListener('scroll', function () {
            const header = document.getElementById('main-header');
            if (window.scrollY > 50) { header.classList.add('scrolled'); } else { header.classList.remove('scrolled'); }
        });
    </script>
    {% block extra_js %}{% endblock %}
</body>
</html>"""
    }
    
    for path, content in templates.items():
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Wrote {path}")

if __name__ == '__main__':
    fix_all_templates()
