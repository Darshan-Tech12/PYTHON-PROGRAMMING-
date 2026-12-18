title = "\t\tD MART"
print(title)
sub_title = "Everything You Need, At Prices You Love"
print(sub_title)

name = input("\nCustomer name:  ")
cont = "********89"

prod = "Rice"
price = 80
qun =2
rs_ = price*qun

prod_1 = "Wheat"
price_1 = 60
qun_1 = 1
rs_1 = price_1*qun_1

prod_2 = "Dal"
price_2 = 120
qun_2 = 2
rs_2 = price_2*qun_2

prod_3 = "jaggery"
price_3 = 80
qun_3 = 1
rs_3 = price_3*qun_3


Tp = rs_+rs_1+rs_2+rs_3
final = "Total Amount: "
disc_0 = (Tp*5)/100

print("Contact: ",cont)
print("--------------------------------------------------------")
print(f"{'Products':<20}{'Price':>5}{'Quantity':>12}{'Amount':>9}")
print("--------------------------------------------------------")
print(f"{prod:<25}{price:>5}{qun:>15}{rs_:>11}")
print(f"{prod_1:<25}{price_1:>2}{qun_1:>15}{rs_1:>12}")
print(f"{prod_2:<25}{price_2:>4}{qun_2:>15}{rs_2:>12}")
print(f"{prod_3:<25}{price_3:>1}{qun_3:>15}{rs_3:>12}")
print("--------------------------------------------------------")
print(f"{final:<19}{Tp:>2}")
print(f"Discount(5%): {disc_0:>8}")
print("--------------------------------------------------------")

f_amt = Tp - disc_0
print(f"Final Amount: {f_amt:.2f}")
print("\n Thank you for shopping! ")
print("\t****************")



