# Amazon Cart System

def delivery(**Items):
    prices = []
    Coupon_Code = {"Krish123", "Shree1212", "Deep5665"}

    for item , (price, quantity) in Items.items():
        print(item, ":", price, ":", quantity)
        subTotal = price * quantity
        # print(subTotal)
        prices.append(subTotal)
    # discount = 0.10
    subTotal = sum(prices)
    print("Subtotal : ", subTotal)
    user_coupon = input("Enter coupoun Code : ")
    if user_coupon in Coupon_Code :
        print("Give discount of 10 %")
        discount = subTotal * 0.10
        print("discount :", discount)
        subTotal -= discount
    else :
        discount = 0

    # print("subTotal : ", subTotal)
    
    # Gst
    gst = 0.18
    gst_Value =subTotal * gst
    print("GST : ", gst_Value)
    subTotal += gst_Value
    # print(subTotal)

    if subTotal >20000:
        print("No delivery charge needed ")
    else:
        delivery_charge = 150
        print("Delivery Charge : ", delivery_charge)
        subTotal += delivery_charge
    print("Final Amount : ", subTotal)
delivery(shoes=(4000,4), Jacket=(5000,6), Shirts=(2000,3), Paints=(1200,6))