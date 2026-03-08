import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'guru_chairs_site.settings')
django.setup()

from furniture.models import Category, Product

def add_instagram_product():
    # Ensure Category exists
    office_cat, _ = Category.objects.get_or_create(
        name="Office Chairs", 
        defaults={'slug': 'office-chairs', 'description': 'Ergonomic and professional seating solutions.'}
    )

    # Create the new product
    product, created = Product.objects.get_or_create(
        slug="royal-blue-velvet-swivel",
        defaults={
            'category': office_cat,
            'name': "Royal Blue Velvet Swivel Chair",
            'description': "A premium, modern revolving chair designed for both office and home-office environments. Features vibrant blue velvet upholstery and a sleek chrome five-star base with vertical channel-tufted stitching.",
            'price': 12500,
            'image': "products/royal-blue-velvet-swivel.png",
            'features': "Royal Blue Velvet, Channel Tufted Backrest, Chrome 5-Star Base, Height Adjustable, 360 Degree Swivel",
            'is_featured': True
        }
    )

    if not created:
        product.image = "products/royal-blue-velvet-swivel.png"
        product.save()

    print("Instagram product added to database successfully!")

if __name__ == '__main__':
    add_instagram_product()
