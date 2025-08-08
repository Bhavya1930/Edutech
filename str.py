import streamlit as st 
import requests
import google.generativeai as genai
genai.configure(api_key="AIzaSyAXNVzQU2ZaJhDJaGCu4-ZXoUPMSEliqT0")
model=genai.GenerativeModel(model_name="gemini-2.0-flash")

st.title("📘Edtech Recommender")
selection=st.sidebar.selectbox("Choose the page",["Submit Learning Data","Recommendation","Feedback","chat tutor"])

if selection == "Submit Learning Data":
    st.header("Submit Learning form ")
    with st.form("submit form"):

        id=st.number_input("Enter user_id")
        topic=st.selectbox("Topic",["Algebra","Trigonometry","probability","Statistics","Calculus","Functions","Limits","Geometry","Derivatives","Linear Equations"])
        tp=st.slider("Enter time spent",1,100)
        qs=st.slider("Enter quiz score",0,100)
        pref=st.selectbox("Preference",["Visual","Text","Audio","interactive"])
        fb=st.text_area("Feedback")
        rate=st.slider("Ratings",0,5)

        sub=st.form_submit_button("Submit")
        if sub:
            data={
                "user_id":id,
                "topic":topic,
                "time_spent":tp,
                "quiz_score":qs,
                "preference":pref,
                "feedback":fb,
                "rating":rate
            }
            res=requests.post("http://127.0.0.1:8000/submit",json=data)
            st.success(res.json()["message"])

elif(selection=="Feedback"):
    st.header("Feedback Sentiment Analysis")
    feedback=st.text_area("Feedback: ")
    if st.button("submit feedback"):
        res=requests.post("http://127.0.0.1:8000/feedback",json={"feedback":feedback})
        st.write(res.json()["Feedback"])

elif(selection=="chat tutor"):
    st.header("📺AI Tutor ChatBot")
    prmt=st.text_input("Ask Your Doubts : ")
    chat=model.start_chat(history=[])
    if st.button("Clear the Doubts"):
        res=chat.send_message(prmt)
        st.write("Tutor Response")
        st.write(res.text)

elif(selection=="Recommendation"):
    userid=st.number_input("Enter the User Id",min_value=1,step=1)
    import requests

userid = 1

try:
    res = requests.get(f"http://127.0.0.1:8000/get_recommend/{userid}")
    res.raise_for_status()  # raise HTTPError if status is 4xx or 5xx
    print(res.json())       # or process your response
except requests.exceptions.ConnectionError:
    print("Failed to connect to server at http://127.0.0.1:8000")
except requests.exceptions.HTTPError as err:
    print(f"HTTP error occurred: {err}")
except Exception as e:
    print(f"An error occurred: {e}")

    response=res.json()
    st.write("Recommended Topics !")
    st.write(response["recommend"])