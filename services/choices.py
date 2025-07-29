

RATING = (
    (1, "★✩✩✩✩"),
    (2, "★★✩✩✩"),
    (3, "★★★✩✩"),
    (4, "★★★★✩"),
    (5, "★★★★★"),
)

GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

PAYMENT_METHOD_CHOICES = (
    ("Credit or Debit Card", "Credit or Debit Card"),
    ("Paypal", "Paypal"),
    ("Cash on Delivery (COD)", "Cash on Delivery (COD)"),
)

ORDER_STATUS_CHOICES = (
    ("Waiting to Payment", "Waiting to Payment"),
    ("Processed", "Processed"),
    ("Shipped", "Shipped"),
    ("Delivered", "Delivered"),
    ("Canceled", "Canceled"),
)


POLICIES_TYPES = (
        ("terms", "Terms of Use"),
        ("privacy", "Privacy Policy"),
)


CONNECTOR_TYPES = (
        ("type1", "Type 1"),
        ("type2", "Type 2"),
        ("tesla", "Tesla"),
        ("gbt_ac", "GB/T AC"),
        ("gbt_dc", "GB/T DC"),
        ("ccs1", "CCS 1"),
        ("ccs2", "CCS 2"),
        ("chademo", "Chademo"),
)

POWER_SPEEDS = (
    ("slow", "Slow (<7kW)"),
    ("medium", "Medium (7-22kW)"),
    ("fast", "Fast (22–50kW)"),
    ("ultrafast", "Ultra Fast (50kW+)"),
)

STATUS_CHOICES = (
    ("available", "Available"),
    ("occupied", "Occupied"),
)


