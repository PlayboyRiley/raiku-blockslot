import streamlit as st
import random
import time

# --- App Layout ---
st.set_page_config(page_title="Raiku Transaction Simulator", page_icon="⚡", layout="centered")

st.title("⚡ Raiku Transaction Reliability Demo")
st.write("""
This interactive demo shows how *Raiku* makes blockchain transactions more reliable.
When the network is congested, normal transactions fail — but with *Raiku reservations*, inclusion is guaranteed.
""")

# --- User Inputs ---
st.sidebar.header("⚙ Simulation Settings")
num_transactions = st.sidebar.slider("Number of Transactions", 4, 12, 8)
block_capacity = st.sidebar.slider("Block Capacity", 2, 10, 4)
network_load = st.sidebar.slider("Network Load (%)", 10, 100, 80)

st.sidebar.markdown("---")
st.sidebar.info("Higher network load → more congestion & random failures.")

# --- Initialize Transactions ---
transactions = [f"Tx{i+1}" for i in range(num_transactions)]

# --- Run Simulation Button ---
if st.button("🚀 Run Simulation"):
    st.subheader("🔴 Normal Solana Mode (Problem)")
    st.write("Transactions are sent randomly into the network...")

    # --- Normal Mode Simulation ---
    random.shuffle(transactions)
    processed, failed = [], []
    progress = st.progress(0)

    for i, tx in enumerate(transactions):
        delay = random.randint(0, 3)
        time.sleep(0.3)

        if random.random() < (network_load / 120):
            if len(processed) < block_capacity:
                st.success(f"{tx} processed after {delay}s ✅")
                processed.append(tx)
            else:
                st.warning(f"{tx} delayed ⏳ ... missed block ❌")
                failed.append(tx)
        else:
            st.error(f"{tx} failed ❌ (network too busy)")
            failed.append(tx)
        progress.progress((i + 1) / len(transactions))

    st.markdown("### 📊 Normal Mode Summary")
    st.write(f"*Processed:* {processed}")
    st.write(f"*Failed:* {failed}")

    st.divider()

    # --- Raiku Mode ---
    st.subheader("🟢 Raiku Mode (Solution)")
    st.write("With Raiku, transactions reserve blockspace *ahead of time*, ensuring inclusion.")

    reservations = dict(zip(transactions[:block_capacity], range(1, block_capacity + 1)))
    waitlist = transactions[block_capacity:]

    progress2 = st.progress(0)
    for i, (tx, slot) in enumerate(reservations.items()):
        st.success(f"{tx} reserved slot #{slot} ⏱ → guaranteed inclusion ✅")
        time.sleep(0.3)
        progress2.progress((i + 1) / block_capacity)

    for tx in waitlist:
        st.warning(f"{tx} not reserved ❌ → must wait for next block")

    st.markdown("### 📊 Raiku Mode Summary")
    st.write(f"*Confirmed Transactions:* {list(reservations.keys())}")
    st.write(f"*Waitlist:* {waitlist}")

else:
    st.info("👈 Adjust simulation settings in the sidebar and click *Run Simulation* to begin.")

# streamlit run my_app.py