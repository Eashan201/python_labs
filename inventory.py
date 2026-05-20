
inventory = {
    "SKU_101": {"name": "Wireless Mouse", "price": 25.00, "stock_count": 50, "category": "Electronics"},
    "SKU_102": {"name": "Gaming Keyboard", "price": 80.00, "stock_count": 0, "category": "Electronics"},
    "SKU_103": {"name": "Yoga Mat", "price": 30.00, "stock_count": 15, "category": "Fitness"},
    "SKU_104": {"name": "Bluetooth Speaker", "price": 120.00, "stock_count": 5, "category": "Electronics"},
    "SKU_105": {"name": "Protein Shaker", "price": 15.00, "stock_count": 0, "category": "Fitness"},
}


def new_inventory(data):

    for details in data:
        items = data[details]
        
        if items["category"] == "Electronics":
            items["price"] = items["price"] * 0.85
            
        if items["stock_count"] == 0:
            items["restock_urgent"] = True
            
        items.setdefault("last_sold", "Never")
        
    return "success"
     
print(new_inventory(inventory)) 
