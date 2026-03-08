import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'guru_chairs_site.settings')
django.setup()

from furniture.models import Product

def update_images():
    # Update image paths
    pro_chair = Product.objects.filter(slug="executive-pro-chair").first()
    if pro_chair:
        pro_chair.image = "products/executive-pro-chair.png"
        pro_chair.save()

    royal_sofa = Product.objects.filter(slug="emerald-royal-sofa").first()
    if royal_sofa:
        royal_sofa.image = "products/emerald-royal-sofa.png"
        royal_sofa.save()

    iron_chair = Product.objects.filter(slug="industrial-iron-chair").first()
    if iron_chair:
        iron_chair.image = "products/industrial-iron-chair.png"
        iron_chair.save()

    print("Product images updated in database!")

if __name__ == '__main__':
    update_images()
