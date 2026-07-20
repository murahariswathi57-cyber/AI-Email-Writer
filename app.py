import streamlit as st

st.title("AI Email Writer")

st.write("Generate professional emails using AI")

purpose = st.text_input("What is the purpose of the email?")

recipient = st.text_input("Who is the email for?")

tone = st.selectbox(
    "Select email tone",
    ["Professional", "Friendly", "Formal", "Casual"]
)
if st.button("Generate Email"):
    if purpose and recipient:
        email = f"""
Subject: Regarding {purpose}

Dear {recipient},

I hope you are doing well.

I am writing this email regarding {purpose.lower()}.
Kindly consider my request and let me know if any further information is required.

Thank you for your time and consideration.

Best regards,
Swathi
"""

        st.subheader("Generated Email")
        st.text_area("Your Email", email, height=250)

    else:
        st.warning("Please fill in all the details.")
  