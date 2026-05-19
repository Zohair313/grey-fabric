import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from api.models import Stock, ContactSettings

def seed_data():
    # Update Contact Settings
    contact, created = ContactSettings.objects.get_or_create(id=1)
    contact.karachi_number = "+923222548132"
    contact.lahore_number = "+923001234567"
    contact.faisalabad_number = "+923111234567"
    contact.default_message = "Hello GRËY! I am interested in your fabric collections."
    contact.save()
    print("Contact settings updated.")

    # Clear existing stocks to re-seed with correct data
    Stock.objects.all().delete()
    print("Existing stock cleared.")

    stocks = [
        {
            'ref_no': 'OX-4020',
            'name': 'Oxford Weave',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '40x20 / 120x60',
            'fabric_width': '58"',
            'weight': '145',
            'stock_quantity': '2400',
            'price_per_meter': '450',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        },
        {
            'ref_no': 'PP-4040',
            'name': 'Poplin Base',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '40x40 / 133x72',
            'fabric_width': '58"',
            'weight': '115',
            'stock_quantity': '1850',
            'price_per_meter': '380',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        },
        {
            'ref_no': 'CB-6060',
            'name': 'Cambric Fine',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '60x60 / 90x88',
            'fabric_width': '58"',
            'weight': '85',
            'stock_quantity': '3200',
            'price_per_meter': '320',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        },
        {
            'ref_no': 'CV-1010',
            'name': 'Heavy Canvas',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '10x10 / 72x40',
            'fabric_width': '58"',
            'weight': '300',
            'stock_quantity': '1400',
            'price_per_meter': '850',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        },
        {
            'ref_no': 'TW-3116',
            'name': 'Twill 3/1',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '16x12 / 108x56',
            'fabric_width': '58"',
            'weight': '285',
            'stock_quantity': '2100',
            'price_per_meter': '620',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        },
        {
            'id': 6,
            'ref_no': 'TW-2120',
            'name': 'Twill 2/1',
            'category': 'Cotton',
            'composition': '100% Cotton',
            'construction': '20x16 / 128x60',
            'fabric_width': '58"',
            'weight': '230',
            'stock_quantity': '2800',
            'price_per_meter': '540',
            'is_grey': True,
            'is_dyed': False,
            'validity_days': 7
        }
    ]

    for item in stocks:
        Stock.objects.create(**item)
    
    print(f"Successfully seeded {len(stocks)} stock items.")

if __name__ == '__main__':
    seed_data()
