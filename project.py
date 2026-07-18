import streamlit as st
st.set_page_config(page_title="Geeta college information chatbot")
st.title("Geeta colege information chatbot")
st.write("Ask me any about geeta college")
user_input=st.text_input("Enter your question:")
def chatbot_response(question):
    question=question.lower()
    if "course" in question or "courses" in question:
        return'''      
        We offers the following courses:
            -BBA
            -BCA
            -BA
            -BCOM'''
    elif "Fees" in question:
        return '''
          BBA-45000
          BCA-35000
          BA-30000
          BCOM-35000
'''
    elif"Timing" in question or "college timing" in question:
        return "Geeta college timimg is from 9:00 AM to 2:30 PM."
    elif "admission" in question:
        return "Admission are open from May to August every year."
    elif "hostel" in question:
        return "Separate Hostel faclities for boys and girls."
    elif "contact" in question:
        return "Geeta college at 9933456781"
    elif "placement" in question:
        return "our placement is provide intership and placement opportunities."
    elif "hello" in question or "hey" in question:
        return "hey welcome to Geeta college ho can i help you."
    else:
        return"sorry i dont help information about that."
if st.button("Ask"):
    if user_input:
        response=chatbot_response(user_input)
        st.success(response)
    
