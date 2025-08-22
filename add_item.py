def add_item(item, items=None):
    items = list(items) if items is not None else []
    items.append(item)
    return items

print(add_item(1))  
print(add_item(2))  
print(add_item(3))  