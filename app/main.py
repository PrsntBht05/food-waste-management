import streamlit as st
import pandas as pd
from db import load_csvs_to_db, run_query, execute, get_connection
from queries import QUERIES

st.set_page_config(page_title="Local Food Wastage Management", layout="wide")
st.title("🍲 Local Food Wastage Management System")

with st.sidebar:
    st.header("Database")
    if st.button("Initialize / Reload from CSVs"):
        try:
            load_csvs_to_db()
            st.success("Database initialized and loaded from CSVs.")
        except Exception as e:
            st.error(f"Error: {e}")

    st.header("Filters")
    city_filter = st.text_input("City filter (optional)", value="")

# --- CRUD Sections ---
st.subheader("➕ Add Records")
tab1, tab2, tab3, tab4 = st.tabs(["Provider", "Receiver", "Food Listing", "Claim"])

with tab1:
    with st.form("add_provider"):
        c1, c2, c3 = st.columns(3)
        with c1:
            pid = st.number_input("Provider_ID", min_value=1, step=1)
            name = st.text_input("Name")
            ptype = st.selectbox("Type", ["Restaurant", "Grocery Store", "Supermarket", "Other"])
        with c2:
            address = st.text_input("Address")
            city = st.text_input("City")
        with c3:
            contact = st.text_input("Contact")
        submitted = st.form_submit_button("Add Provider")
        if submitted:
            execute("INSERT OR REPLACE INTO Providers VALUES (?,?,?,?,?,?)",
                    [int(pid), name, ptype, address, city, contact])
            st.success("Provider added/updated.")

with tab2:
    with st.form("add_receiver"):
        c1, c2 = st.columns(2)
        with c1:
            rid = st.number_input("Receiver_ID", min_value=1, step=1)
            rname = st.text_input("Name")
            rtype = st.selectbox("Type", ["NGO", "Community Center", "Individual"])
        with c2:
            rcity = st.text_input("City")
            rcontact = st.text_input("Contact")
        submitted = st.form_submit_button("Add Receiver")
        if submitted:
            execute("INSERT OR REPLACE INTO Receivers VALUES (?,?,?,?,?)",
                    [int(rid), rname, rtype, rcity, rcontact])
            st.success("Receiver added/updated.")

with tab3:
    with st.form("add_listing"):
        c1, c2, c3 = st.columns(3)
        with c1:
            fid = st.number_input("Food_ID", min_value=1, step=1)
            fname = st.text_input("Food_Name")
            qty = st.number_input("Quantity", min_value=0, step=1)
        with c2:
            exp = st.date_input("Expiry_Date")
            pid2 = st.number_input("Provider_ID (existing)", min_value=1, step=1)
            ptype2 = st.text_input("Provider_Type")
        with c3:
            loc = st.text_input("Location")
            ftype = st.selectbox("Food_Type", ["Vegetarian", "Non-Vegetarian", "Vegan"])
            meal = st.selectbox("Meal_Type", ["Breakfast", "Lunch", "Dinner", "Snacks"])
        submitted = st.form_submit_button("Add Listing")
        if submitted:
            execute("INSERT OR REPLACE INTO Food_Listings VALUES (?,?,?,?,?,?,?,?,?)",
                    [int(fid), fname, int(qty), str(exp), int(pid2), ptype2, loc, ftype, meal])
            st.success("Food listing added/updated.")

with tab4:
    with st.form("add_claim"):
        c1, c2, c3 = st.columns(3)
        with c1:
            cid = st.number_input("Claim_ID", min_value=1, step=1)
            food_id = st.number_input("Food_ID", min_value=1, step=1)
        with c2:
            recv_id = st.number_input("Receiver_ID", min_value=1, step=1)
            status = st.selectbox("Status", ["Pending", "Completed", "Cancelled"])
        with c3:
            ts = st.text_input("Timestamp (YYYY-MM-DD HH:MM:SS)", value="")
        submitted = st.form_submit_button("Add Claim")
        if submitted:
            execute("INSERT OR REPLACE INTO Claims VALUES (?,?,?,?,?)",
                    [int(cid), int(food_id), int(recv_id), status, ts])
            st.success("Claim added/updated.")

st.subheader("🛠 Update / Delete")
colU, colD = st.columns(2)

with colU:
    with st.form("update_claim_status"):
        ucid = st.number_input("Claim_ID to update", min_value=1, step=1)
        new_status = st.selectbox("New Status", ["Pending", "Completed", "Cancelled"])
        submit_u = st.form_submit_button("Update Status")
        if submit_u:
            execute("UPDATE Claims SET Status=? WHERE Claim_ID=?",
                    [new_status, int(ucid)])
            st.success("Status updated.")

with colD:
    with st.form("delete_listing"):
        dfid = st.number_input("Food_ID to delete", min_value=1, step=1)
        submit_d = st.form_submit_button("Delete Listing")
        if submit_d:
            execute("DELETE FROM Food_Listings WHERE Food_ID=?", [int(dfid)])
            st.warning("Listing deleted (if existed).")

# --- Insights & Queries ---
st.subheader("📊 Insights")
if city_filter:
    st.markdown(f"**City filter:** `{city_filter}`")

# Show core KPIs
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Total Food Available", int(run_query(QUERIES["total_food_available"])["total_quantity"].iloc[0]))
kpi2.metric("Total Providers", int(run_query("SELECT COUNT(*) as c FROM Providers")["c"].iloc[0]))
kpi3.metric("Total Claims", int(run_query("SELECT COUNT(*) as c FROM Claims")["c"].iloc[0]))

st.divider()
st.write("### Run Prebuilt Queries")

def show_df(title, sql, params=None):
    st.write(f"**{title}**")
    df = run_query(sql, params=params or [])
    st.dataframe(df, use_container_width=True)

show_df("Providers by City", QUERIES["providers_by_city"])
show_df("Receivers by City", QUERIES["receivers_by_city"])
show_df("Top Provider Types", QUERIES["top_provider_types"])

if city_filter:
    show_df(f"Provider Contacts in {city_filter}", QUERIES["provider_contacts_in_city"], [city_filter])

show_df("Total Food Available", QUERIES["total_food_available"])
show_df("Listings by City", QUERIES["listings_by_city"])
show_df("Common Food Types", QUERIES["common_food_types"])
show_df("Claims per Food Item", QUERIES["claims_per_food_item"])
show_df("Top Providers by Successful Claims", QUERIES["top_providers_by_success"])
show_df("Claims Status Breakdown", QUERIES["claims_status_breakdown"])
show_df("Average Quantity per Receiver", QUERIES["avg_quantity_per_receiver"])
show_df("Most Claimed Meal Type", QUERIES["most_claimed_meal_type"])
show_df("Total Quantity by Provider", QUERIES["total_qty_by_provider"])
show_df("Expiring Soon (<= 1 day)", QUERIES["expiring_soon"])
show_df("Unclaimed Items", QUERIES["unclaimed_items"])
show_df("Providers with No Listings", QUERIES["providers_with_no_listings"])

st.divider()
st.caption("Tip: Use the sidebar button to reinitialize DB after editing CSVs.")
