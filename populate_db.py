import os
import django
from django.utils.text import slugify

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'guru_chairs_site.settings')
django.setup()

from furniture.models import Category, Product

def populate():
    # Clear existing data
    Product.objects.all().delete()
    Category.objects.all().delete()

    # Create Categories
    office_cat = Category.objects.create(name="Office Chairs", slug="office-chairs", description="Ergonomic and professional seating solutions.")
    sofa_cat = Category.objects.create(name="Sofa Sets", slug="sofa-sets", description="Luxury and comfort for your living spaces.")
    cafe_cat = Category.objects.create(name="Cafe & Restaurant", slug="cafe-restaurant", description="Stylish and durable chairs for dining.")

    # Products for Office Chairs
    Product.objects.create(
        category=office_cat,
        name="Executive Pro Chair",
        slug="executive-pro-chair",
        description="Premium ergonomic chair with lumbar support and swivel base.",
        price=15500,
        features="Adjustable Height, Swivel Base, Padded Armrests, Lumbar Support",
        is_featured=True
    )
    
    Product.objects.create(
        category=office_cat,
        name="Visitor Sleek Chair",
        slug="visitor-sleek-chair",
        description="Minimalist design for modern office reception areas.",
        price=4500,
        features="Breathable Mesh, Sturdy Iron Frame, Stackable Design",
        is_featured=False
    )

    # Products for Sofa Sets
    Product.objects.create(
        category=sofa_cat,
        name="Emerald Royal Sofa",
        slug="emerald-royal-sofa",
        description="A statement piece in deep emerald velvet with gold accents.",
        price=45000,
        features="Velvet Fabric, Solid Wood Frame, Gold Finish Legs",
        is_featured=True
    )

    # Products for Cafe
    Product.objects.create(
        category=cafe_cat,
        name="Industrial Iron Chair",
        slug="industrial-iron-chair",
        description="Durable and stylish iron design perfect for cafes and patios.",
        price=3200,
        features="Powder Coated Iron, Weather Resistant, Modern Aesthetic",
        is_featured=True
    )

    print("Database populated successfully!")

if __name__ == '__main__':
    populate()
