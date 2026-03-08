import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'guru_chairs_site.settings')
django.setup()

from furniture.models import Category, Product

def add_more_instagram_products():
    # Ensure Categories exist
    office_cat, _ = Category.objects.get_or_create(name="Office Chairs", defaults={'slug': 'office-chairs'})
    cafe_cat, _ = Category.objects.get_or_create(name="Cafe & Restaurant", defaults={'slug': 'cafe-restaurant'})
    
    # Create or update Brown Executive Chair
    Product.objects.update_or_create(
        slug="executive-brown-leather",
        defaults={
            'category': office_cat,
            'name': "Luxury Brown Executive Chair",
            'description': "High-back executive chair upholstered in premium tan-brown leather with deep horizontal padded segments for ultimate comfort.",
            'price': 18500,
            'image': "products/executive-brown-leather.png",
            'features': "Premium Tan Leather, Segmented Padding, Fully Padded Armrests, Heavy-Duty Swivel Base",
            'is_featured': True
        }
    )

    # Create or update Cafe Folding Chair
    Product.objects.update_or_create(
        slug="cafe-folding-blue",
        defaults={
            'category': cafe_cat,
            'name': "Modern Blue Folding Chair",
            'description': "Sleek and portable folding chair with a vibrant blue matte finish. Perfect for cafes, events, and modern commercial spaces.",
            'price': 2800,
            'image': "products/cafe-folding-blue.png",
            'features': "Portable Folding Design, Powder Coated Steel Frame, Built-in Handle, Vibrant Matte Finish",
            'is_featured': False
        }
    )

    # Create or update Cylindrical Pouf
    Product.objects.update_or_create(
        slug="cylindrical-pouf-maroon",
        defaults={
            'category': cafe_cat, # Fitting it into cafe/restaurant for now or creating 'Decor'
            'name': "Royal Maroon Cylindrical Pouf",
            'description': "Elegant decorative accent stool upholstered in deep maroon velvet with a signature gold metallic band at the base.",
            'price': 3500,
            'image': "products/cylindrical-pouf-maroon.png",
            'features': "Deep Maroon Velvet, Gold Metallic Base, Compact Footprint, Luxury Aesthetic",
            'is_featured': True
        }
    )

    print("More Instagram products added to database successfully!")

if __name__ == '__main__':
    add_more_instagram_products()
