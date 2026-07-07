def process_purchase():
    filename = input("Enter the file name: ")
    
    # Adding .txt if user didn't include it
    if not filename.endswith(".txt"):
        filename += ".txt"
        
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
            
        items_purchased = 0
        free_items = 0
        total_amount = 0
        discount = 0
        
        for line in lines:
            line = line.strip()
            if not line: # Skip blank lines
                continue
                
            parts = line.split()
            
            # Check for the discount line
            if parts[0].lower() == "discount":
                discount = int(parts[1])
            # Check for free items
            elif "free" in line.lower():
                free_items += 1
            # Handle regular items
            else:
                try:
                    price = int(parts[1])
                    total_amount += price
                    items_purchased += 1
                except (ValueError, IndexError):
                    continue

        print(f"No of items purchased: {items_purchased}")
        print(f"No of free items: {free_items}")
        print(f"Amount to pay: {total_amount}")
        print(f"Discount given: {discount}")
        print(f"Final amount paid: {total_amount - discount}")

    except FileNotFoundError:
        print("Error: The file was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    process_purchase()