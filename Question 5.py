def computeNetItemCost(itemBasePrice, voucherDiscount):
    return itemBasePrice - voucherDiscount

itemPrice = 28500
voucher = 4500
delivery = 1500

netCost = computeNetItemCost(itemPrice, voucher)
totalCost = netCost + delivery

print("--- Invoice ---")
print("Item Price:", itemPrice)
print("Voucher Discount:", voucher)
print("Discounted Price:", netCost)
print("Delivery Fee:", delivery)
print("Total Cost:", totalCost)