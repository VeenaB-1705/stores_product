for i in range(5):

    shoes_name = input("Enter shoes name:")
    shoes_price = int(input("Enter shoes price:"))

    clothes_name = input("Enter clothes name:")
    clothes_price = int(input("Enter clothes price:"))

    smartphone_name = input("Enter smartphone name:")
    smartphone_price = int(input("Enter smartphone price:"))

    smartwatch_name = input("Enter smartwatch name:")
    smartwatch_price = int(input("Enter smartwatch price:"))

    
    bluetooth_name = input("Enter bluetooth name:")
    bluetooth_price = int(input("Enter bluetooth price:"))

    total = shoes_price + clothes_price + smartphone_price + smartwatch_price

    print("Shoes:", shoes_name, "Shoes Price:", shoes_price)
    print("Clothes:", clothes_name, "Clothes Price:", clothes_price)
    print("Smartphone:", smartphone_name, "Smartphone Price:", smartphone_price)
    print("Smartwatch:", smartwatch_name, "Smartwatch Price:", smartwatch_price)

    print("Bluetooth:",bluetooth_name,"Bluetooth price",bluetooth_price)

    print("Total:", total)
