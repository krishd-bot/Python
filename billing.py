def BillOfShop(**items):
    bill = []

    for item, price in items.items():
        print(item, ":", price)
        bill.append(price)

    subTotal = sum(bill)
    print("subTotal : ", subTotal)
    if subTotal > 50000:
        discount = subTotal * 0.10
    else :
        discount = 0

        # return discount
    subTotal -=discount
    print("discount : ", discount, "Now bill after discount : ", subTotal)
    # print(subTotal)
    
    gst = subTotal * 0.18
    print("GST : ",gst)
    subTotal +=gst
    extraCharge = 500
    subTotal += extraCharge
    print("Extra charge : ", extraCharge)
    final_Bill = subTotal
    print("Final bill : ", final_Bill)




BillOfShop(laptop=20000, tablet=18000,Mobile= 6000, study=100000)