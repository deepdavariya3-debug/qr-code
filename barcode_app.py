import streamlit as st
import io
from barcode import Code128
from barcode.writer import ImageWriter

# --- CONFIGURATION ---
st.set_page_config(page_title="Pro Barcode Generator", page_icon="🏷️")

st.title("🏷️ Pro Barcode Generator")
st.caption("તમારી પ્રોડક્ટ માટે ફ્રી બારકોડ બનાવો અને ડાઉનલોડ કરો.")

# --- 1. INPUT SECTION ---
col1, col2 = st.columns(2)

with col1:
    # યુઝર અહીં કોડ નાખશે (દા.ત. પ્રોડક્ટ ID)
    user_code = st.text_input("Enter Product Code / Text:", placeholder="Ex: PROD-101 or 987654321")

with col2:
    # બારકોડની સાઈઝ સેટિંગ્સ
    bar_width = st.slider("Bar Width (જાડાઈ)", 0.2, 1.0, 0.4)

st.divider()

# --- 2. GENERATE BARCODE ---
if user_code:
    try:
        # મેમરીમાં ઈમેજ બનાવવા માટે BytesIO નો ઉપયોગ (ફાઈલ સેવ કર્યા વગર)
        buffer = io.BytesIO()
        
        # બારકોડ જનરેટ કરો
        # Code128 એ સૌથી કોમન ફોર્મેટ છે
        my_barcode = Code128(user_code, writer=ImageWriter())
        
        # બારકોડને બફરમાં લખો (Options થી સાઈઝ કંટ્રોલ થાય)
        my_barcode.write(buffer, options={"module_width": bar_width, "module_height": 10.0, "font_size": 10})
        
        # ઈમેજ બતાવવા માટે
        st.subheader("Your Barcode:")
        st.image(buffer, caption=f"Code: {user_code}")
        
        # --- 3. DOWNLOAD BUTTON ---
        # ડાઉનલોડ માટે બફરને ફરીથી શરૂઆતમાં લઈ જવું પડે
        buffer.seek(0)
        
        st.download_button(
            label="📥 Download PNG Image",
            data=buffer,
            file_name=f"barcode_{user_code}.png",
            mime="image/png"
        )
        
        st.success("✅ બારકોડ તૈયાર છે! તમે તેને પ્રિન્ટ કરી શકો છો.")

    except Exception as e:
        st.error(f"Error: {e}")
        st.info("નોંધ: કોડમાં માત્ર અંગ્રેજી અક્ષરો અને નંબરો વાપરો.")
else:
    st.info("👆 ઉપર બોક્સમાં પ્રોડક્ટ કોડ લખો એટલે બારકોડ દેખાશે.")

# --- SIDEBAR INFO ---
st.sidebar.header("About")
st.sidebar.markdown("""
આ **Code128** બારકોડ છે. 
આનો ઉપયોગ:
- પ્રોડક્ટ લેબલિંગ (MRP Stickers)
- ID Cards
- Inventory Management
માટે થાય છે.
""")