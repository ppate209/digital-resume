import json
from PIL import Image
import requests
import docx
import streamlit as st
from streamlit.elements.lib.layout_utils import Height
from streamlit_lottie import st_lottie

# Emojis was used here: https://www.webfx.com/tools/emoji-cheat-sheet/
st.set_page_config(page_title="My Webpage", page_icon=":tada:", layout="wide")

def load_lottiefile(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)

# def load_lottieurl(url):
    # r = requests.get(url)
    # if r.status_code != 200:
       # return None
   # return r.json() 

# Using local CSS file to style the webpage
def local_css(file_name):
    with open("style/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style/style.css")

#---LOAD ASSETS---
lottie_coding = load_lottiefile("lottiefiles/database.json")
img_cisa = Image.open("images/cisa.png")
img_award = Image.open("images/award.png")

img_parth = Image.open("images/parth.jpg")
target_height = 400
calculated_width = int((target_height / img_parth.height) * img_parth.width)
img_parth = img_parth.resize((calculated_width, target_height))


# lottie_coding = load_lottieurl("https://app.lottiefiles.com/share/0bf5014b-903b-4bc2-b137-930cb065eace")


# ---HEADER SECTION---
with st.container():
    image_column, text_column = st.columns((1, 4))
    with image_column:
        st.image(img_parth)
    with text_column:
        st.subheader("Hi, I am Parth Patel :wave:")
        st.title("An IT Auditor From Chicago :cityscape:")
        st.write("I am passionate about ITGCs, ITACs, and Cybersecurity through usage of techonolgy to further enhance the effectiveness and efficiency of IT Auditing.")
        #st.write("[Learn More] (https://www.linkedin.com/in/parth-patel-cisa-35342b124/)")

#---WHAT I DO---
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)
    with left_column:
        st.header("What I Do")
        st.write("##")
        st.write(
            """
            With just about 3 years of experience in IT Auditing, I have background in:
            - ITGCs (Information Technology General Controls) and ITACs (Information Technology Application Controls)
            - Cybersecurity and Risk Assessment
            - IT Audit Planning and Execution
            - SOX Compliance
            - COSO Framework
            - IT Audit Reporting and Communication
            - Governance, Risk, and Compliance (GRC) Tools
            - Systems, Applications, and Products in Data Processing (SAP) and other ERP systems

            Full list of work experience and skills are shown within my LinkedIn profile or see my resume.
            """
        )
        st.write("[LinkedIn] (https://www.linkedin.com/in/parth-patel-cisa-35342b124/)")
        st.write("[Resume] (Parth_Patel_Resume.pdf)")
        #---Open Resume through download as pdf document---
        with open("Parth_Patel_Resume.pdf", "rb") as pdf_file:
                    pdf_bytes = pdf_file.read()
                    st.download_button(
                        label="Download Resume",
                        data=pdf_bytes,
                        file_name="Parth_Patel_Resume.pdf",
                        mime="application/pdf"
                    )
        st.pdf("Parth_Patel_Resume.pdf", height=400)

#---Aligning Download Resume Button to the left---
    st.markdown(
        """
        <style>
        div.st.download_button > button {
            justify-context: flex-start; text-align: center;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
        
    with right_column:
        st_lottie(lottie_coding, 
                  height=300, 
                  key="database",
                  speed=1,
                  reverse=False,
                  loop=True,
                  quality="high",
                  width="100%",
                  )

    with st.container():
        st.write("---")
        st.header("Awards & Certifications")
        st.write("##")
        image_column, text_column = st.columns((1, 2))
        with image_column:
            st.image(img_cisa)
        with text_column:
            st.subheader("Certified Information Systems Auditor (CISA)")
            st.write(
                """
                The CISA certification is globally recognized and demonstrates expertise in information systems auditing, control, and security. 
                It validates the ability to assess vulnerabilities, report on compliance, and institute controls within an enterprise.
                """
                #source: https://www.isaca.org/credentialing/cisa
            )
        st.write("##")
        image_column, text_column = st.columns((1, 2))
        with image_column:
            st.image(img_award)
        with text_column:
            st.subheader("Edward A. and Mary C. Goglin Endowed Award in Accountancy")
            st.write(
                """
                This award is given to a student who has demonstrated outstanding academic achievement and leadership in the field of accountancy.
                """
                #source: https://depaul.academicworks.com/donors/edward-mary-goglin
            )

#---CONTACT---
with st.container():
    st.write("---")
    st.header("Reach Out To Me!")
    st.write("##")

# Reference: https://formsubmit.co/ 
    contact_form = """
   <form action="https://formsubmit.co/94b7fe389639aa0f7e526720a538cb15" method="POST">
     <input type="hidden" name="_captcha" value="false">
             <input type="text" name="name" placeholder="Your Name" required>
             <input type="email" name="email" placeholder="Your Email" required>
             <textarea name="message" placeholder="Your Message" required></textarea>
             <button type="submit">Send Message</button>
    </form>
    """

    left_column, right_column = st.columns(2)
    with left_column:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_column:
        st.empty()