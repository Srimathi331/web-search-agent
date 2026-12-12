# app.py: the web page. Run with: python -m streamlit run app.py

import re  # find links inside the answer
import streamlit as st  # library for building the web page
from answer import agent  # our agent from answer.py
import groq  # needed to catch Groq errors
from firecrawl.v2.utils import error_handler as fc  # Firecrawl's error types
from pydantic import ValidationError  # error raised when the JSON has the wrong shape

st.title("Website Search Agent")  # heading at the top of the page

with st.form("ask"):  # group the inputs so nothing runs until the button is clicked
    question = st.text_input("Ask a question")  # text box
    as_json = st.checkbox("Return JSON")  # tick box for JSON output
    submitted = st.form_submit_button("Ask")  # True when the button is clicked

if submitted and question.strip():
    st.session_state.count = st.session_state.get("count", 0) + 1  # count this visitor's questions
    if st.session_state.count > 3:  # allow only 3 per visit
        st.info("Demo limit reached: 3 questions per visit.")
        st.stop()  # continue only if clicked and the box is not empty
        
    try:  # run the code and catch any errors below
        with st.spinner("Working..."):  # show a loading animation
            result = agent(question.strip(), as_json)  # get the answer
    except fc.PaymentRequiredError:  # Firecrawl has no credits left
        st.error("Firecrawl credits are used up.")  # show a red message
        st.stop()  # stop here
    except (fc.RateLimitError, groq.RateLimitError):  # too many requests
        st.warning("Rate limit reached. Wait a minute and try again.")  # show a yellow message
        st.stop()  # stop here
    except (fc.UnauthorizedError, groq.AuthenticationError):  # wrong API key
        st.error("An API key is wrong. Check your .env file.")  # explain how to fix it
        st.stop()  # stop here
    except ValidationError:  # model's JSON did not match the expected shape
        st.error("The model returned badly formed JSON. Please ask again.")  # ask to retry
        st.stop()  # stop here
    except Exception as err:  # any other error
        st.error(f"Something went wrong: {err}")  # show the error text
        st.stop()  # stop here

    if as_json:  # JSON was requested
        st.code(result, language="json")  # show it in a code box with colours
    else:  # normal answer
        st.markdown(result)  # show it as formatted text

    links = re.findall(r"https?://[^\s\"'<>()\[\]【】|]+", result)  # collect every web link
    if links:  # if at least one link was found
        st.subheader("Sources")  # small heading
        for link in dict.fromkeys(l.rstrip(".,") for l in links):  # no duplicates
            st.markdown(f"- {link}")  # show each link as a bullet
