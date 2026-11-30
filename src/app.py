import hashlib
import yaml

def load_inventory(content):
    return yaml.safe_load(content)

def calculate_total(items):
    return sum(
        item["price"]*item["quantity"]
        for item in items
    )
    
def generate_checksum(content):
    return hashlib.sha256(content.encode()).hexdigest()

def get_low_stock_items(items, threshold=5):
    return[
        item for item in items
        if item ["quantity"] < threshold
     ]