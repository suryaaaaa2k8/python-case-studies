# Retail Billing Test Cases

| Test | Input / condition | Expected result | Purpose |
|---|---|---|---|
| TC1 | Sample subtotal ₹57,600 | 10% tier, discount capped at ₹1,000 | Verify high-value discount cap |
| TC2 | Subtotal ₹25,000 | 5% discount = ₹1,000 | Verify middle discount tier |
| TC3 | Subtotal ₹15,000 | 0% discount | Verify no-discount tier |
| TC4 | Electronics item subtotal ₹10,000 | Tax = ₹1,800 (18%) | Verify electronics tax |
| TC5 | Clothing item subtotal ₹1,000 | Tax = ₹120 (12%) | Verify clothing tax |
| TC6 | Grocery item subtotal ₹1,000 | Tax = ₹50 (5%) | Verify grocery tax |
| TC7 | Sample items listed in source | Subtotal ₹57,600; tax ₹10,068; discount ₹1,000; final ₹66,668 | Verify complete bill |
