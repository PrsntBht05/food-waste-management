QUERIES = {
    # Providers & Receivers
    "providers_by_city": """
        SELECT City, COUNT(*) AS total_providers
        FROM Providers GROUP BY City ORDER BY total_providers DESC;
    """,
    "receivers_by_city": """
        SELECT City, COUNT(*) AS total_receivers
        FROM Receivers GROUP BY City ORDER BY total_receivers DESC;
    """,
    "top_provider_types": """
        SELECT Type, COUNT(*) AS total
        FROM Providers GROUP BY Type ORDER BY total DESC;
    """,
    "provider_contacts_in_city": """
        SELECT Name, Type, Address, Contact
        FROM Providers WHERE City = ? ORDER BY Name;
    """,
    "top_receivers_by_claims": """
        SELECT r.Name, COUNT(*) AS claims
        FROM Claims c JOIN Receivers r ON c.Receiver_ID = r.Receiver_ID
        GROUP BY r.Receiver_ID ORDER BY claims DESC LIMIT 10;
    """,

    # Food Listings & Availability
    "total_food_available": """
        SELECT COALESCE(SUM(Quantity),0) AS total_quantity FROM Food_Listings;
    """,
    "listings_by_city": """
        SELECT Location AS City, COUNT(*) AS listings
        FROM Food_Listings GROUP BY Location ORDER BY listings DESC;
    """,
    "common_food_types": """
        SELECT Food_Type, COUNT(*) AS cnt
        FROM Food_Listings GROUP BY Food_Type ORDER BY cnt DESC;
    """,

    # Claims & Distribution
    "claims_per_food_item": """
        SELECT f.Food_Name, COUNT(c.Claim_ID) AS total_claims
        FROM Food_Listings f LEFT JOIN Claims c ON f.Food_ID = c.Food_ID
        GROUP BY f.Food_ID ORDER BY total_claims DESC;
    """,
    "top_providers_by_success": """
        SELECT p.Name, COUNT(*) AS successful_claims
        FROM Claims c
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        JOIN Providers p ON f.Provider_ID = p.Provider_ID
        WHERE c.Status = 'Completed'
        GROUP BY p.Provider_ID ORDER BY successful_claims DESC;
    """,
    "claims_status_breakdown": """
        SELECT Status, COUNT(*) AS total FROM Claims GROUP BY Status;
    """,

    # Analysis & Insights
    "avg_quantity_per_receiver": """
        SELECT r.Name, AVG(f.Quantity) AS avg_qty
        FROM Claims c
        JOIN Receivers r ON c.Receiver_ID = r.Receiver_ID
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        GROUP BY r.Receiver_ID ORDER BY avg_qty DESC;
    """,
    "most_claimed_meal_type": """
        SELECT f.Meal_Type, COUNT(*) AS cnt
        FROM Claims c JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        GROUP BY f.Meal_Type ORDER BY cnt DESC;
    """,
    "total_qty_by_provider": """
        SELECT p.Name, COALESCE(SUM(f.Quantity),0) AS total_qty
        FROM Providers p LEFT JOIN Food_Listings f ON p.Provider_ID = f.Provider_ID
        GROUP BY p.Provider_ID ORDER BY total_qty DESC;
    """,

    # Extras to hit 15+
    "expiring_soon": """
        SELECT Food_Name, Quantity, Expiry_Date, Location
        FROM Food_Listings
        WHERE date(Expiry_Date) <= date('now','+1 day')
        ORDER BY Expiry_Date ASC;
    """,
    "unclaimed_items": """
        SELECT f.Food_Name, f.Quantity, f.Location
        FROM Food_Listings f
        LEFT JOIN Claims c ON f.Food_ID = c.Food_ID
        WHERE c.Claim_ID IS NULL;
    """,
    "providers_with_no_listings": """
        SELECT p.Name, p.City FROM Providers p
        LEFT JOIN Food_Listings f ON p.Provider_ID = f.Provider_ID
        WHERE f.Food_ID IS NULL;
    """
}
