import streamlit as st

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Hijab Store", layout="wide")

st.title("Hijab Store")
st.write("Simple shopping app built with Streamlit")

# ---------------- PRODUCTS ----------------
products = [
    {"name": "Pashmina Hijab", "price": 240},
    {"name": "Cotton Hijab", "price": 240},
    {"name": "Silk Hijab", "price": 240},
    {"name": "Lace Hijab", "price": 240},
]

# ---------------- SESSION STATE ----------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------- MENU ----------------
menu = st.sidebar.selectbox(
    "Navigation",
    ["View Products", "Cart"]
)

# ---------------- VIEW PRODUCTS ----------------
if menu == "View Products":
    st.header("Products")

    for product in products:
        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            st.subheader(product["name"])
            st.write(f"Price: ₹{product['price']}")

        with col2:
            qty = st.number_input(
                f"Qty ({product['name']})",
                min_value=1,
                max_value=10,
                key=product["name"]
            )

        with col3:
            if st.button("Add", key=product["name"] + "_btn"):
                st.session_state.cart.append({
                    "name": product["name"],
                    "price": product["price"],
                    "qty": qty
                })
                st.success(f"{product['name']} added to cart")

# ---------------- CART ----------------
if menu == "Cart":
    st.header("Your Cart")

    if len(st.session_state.cart) == 0:
        st.write("Cart is empty")
    else:
        total = 0

        for item in st.session_state.cart:
            st.write(f"{item['name']} | Qty: {item['qty']} | ₹{item['price'] * item['qty']}")
            total += item["price"] * item["qty"]

        st.subheader(f"Total: ₹{total}")

        if st.button("Checkout"):
            st.success("Order placed successfully!")
            st.session_state.cart = []
