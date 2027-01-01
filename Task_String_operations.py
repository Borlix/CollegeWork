customer_name = "Peace"
amount = 7000
txn_date = "02-Dec-2026"
bank_name = "Global Bank"

width = 40
border = "=" * width

print(border)
print(f"{bank_name.upper():^{width}}")
print(f"{'TRANSACTION RECEIPT':^{width}}")
print(border)
print(f"{'Account Holder:':<25}{customer_name:>{width - 25}}")
print(f"{'Date:':<25}{txn_date:>{width - 25}}")
print(f"{'Credited Amount:':<25}{f'NPR {amount:,.2f}':>{width - 25}}")
