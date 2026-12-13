#Q7. Stock check with tuples . Unpack each tuple in the loop, then: print the items that are out of stock (quantity 0) print the items with low stock (1 to 4) print the total stock value (price × quantity, added up)

products = [("Laptop", 150000, 3), ("Mouse", 2500, 0), ("Keyboard", 5000, 12), ("Monitor", 45000, 2)] 
low_stock=[]
out_of_stock=[]
total_stock_value=0

for name,price,quantity in products:
    
    total_stock_value += price * quantity

    if quantity <= 0:
       
        out_of_stock.append(name)
    elif 1 < quantity < 4:
    
        low_stock.append(name)
        
print(low_stock,'low stock')
print(out_of_stock,'out of stock')
print(total_stock_value,'Total')
    
    