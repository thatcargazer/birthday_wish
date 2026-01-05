import streamlit as st
from datetime import datetime
import pytz
import time

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Pirandhanaal Vaalthukkal 💛",
    layout="centered"
)

ist = pytz.timezone("Asia/Kolkata")
start_time = ist.localize(datetime(2025, 12, 27, 2, 8, 0))

# ---------------- LANDING ----------------
st.title("Pirandhanaal Vaalthukkal 💛")

st.write("""
HAAAN VAALTHUKKAL VAALTHUKKAL.....
""")

if "started" not in st.session_state:
    st.session_state.started = False

if st.button("✨ Chikko pannuvom"):
    st.session_state.started = True

# ---------------- MAIN CONTENT ----------------
if st.session_state.started:

    st.divider()

    # -------- TIME COUNTER --------
    st.header("😎 Since We Chose US")

    counter = st.empty()

    now = datetime.now(ist)
    delta = now - start_time

    days = delta.days
    hours, rem = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(rem, 60)

    counter.markdown(
        f"""
        ### ⏳ We've Been Together For  
        **{days} days** 💀  
        **{hours} hours** 💀 
        **{minutes} minutes**💀   
        **{seconds} seconds** 💀  
        """
    )

    time.sleep(1)
    st.experimental_rerun()

# ---------------- ORIGIN STORY ----------------
st.divider()
st.header("Nammadhaaan🌻")

st.write("""
It did start with brainrot.... 
         special thanks to 
         THOOKUDURAI and GANGSTER GANESHHHH
         and all the meme carssss 

and how can I not mention **Vanquish**.
""")

if st.button(" HeeHee"):
    st.markdown("""
    I wasn't ready for this, you were completely out of syllabus, 
    just spawned out of nowhere....
    I thought I was too niche to make heartfelt confessions like this,
    but ntg went planned right from the moment you entered....
    AND YEAHHHHHHHH...!!!!!!!!!!!
        (idhukku mela enna solradhu nnu therila)

    
    """)

# ---------------- LOVE SECTION ----------------
st.divider()
st.header("Edho sollanum nnu thonuchu")

st.write("""
• You make distance feel smaller  
• You feel like home, even miles away  
• You listen — really listen  
• You chose me, and keep choosing me
• Oru paiyanaala oru ponna indha  alavukku kaadhalikka mudiyum
  nnu unkitta dhaan therinjiketen
         andha ponne naandhaan nnu therindhappin
         vera enna venum enakku
• Sometimes I wonder to see myself from your eyes
• AND REMEMBER.... "oore poraama padra alavukku unna naa paathuppen"   
""")

# ---------------- FINAL LETTER ----------------
st.divider()
st.header("VAA ARUNAACHALAAM, NEE VARUVA NNU ENAKKU THERIYUM")

st.write("""
Happy Birthday 💛  

I know this wish is very basic and boring but mannikavum ennoda sakthi kku 
all I can do for now is only this.
""")

st.write("— Yours ")
