from src.app import(
    load_inventory,
    calculate_total,
    generate_checksum,
    get_low_stock_items,
)

def test_load_inventory():
    content = "name: Laptop\nquantity: 10"
    result = load_inventory(content)
    assert result["name"] == "Laptop"
    assert result["quantity"] == 10
    
def test_calculate_total():
    items = [
        {"price": 100, "quantity": 2},
        {"price": 50, "quantity": 3},
    ]
    assert calculate_total(items) == 350
    
def test_empty_inventory():
    assert calculate_total([]) == 0
    
def test_generate_checksum():
    result = generate_checksum("abc")
    
    assert len(result) == 64
    assert result == (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )        
def test_low_stock_item():
    items = [
        {"name": "Laptop", "quantity": 2},
        {"name": "Monitor", "quantity": 10},
    ]
    
    result = get_low_stock_items(items)
    assert len(result) == 1
    assert result[0]["name"] == "Laptop"
