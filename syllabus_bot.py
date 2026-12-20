import os

import anthropic
import streamlit as st

from syllabus import (
    GUIDE_TEMPLATES,
    SYSTEM_PROMPT,
    build_user_message,
    guide_prompt,
    subjects,
    syllabus_dict,
)

MODEL = os.environ.get("SYLLABUS_GPT_MODEL", "claude-opus-5-5")


def make_client() -> anthropic.Anthropic:
    """Use `apikey` from .streamlit/secrets.toml if present, else the SDK's default credentials."""
    try:
        key = st.secrets.get("apikey")
    except FileNotFoundError:
        key = None
    return anthropic.Anthropic(api_key=key) if key else anthropic.Anthropic()


def stream_answer(client: anthropic.Anthropic, subject: str, unit: str, question: str):
    """Yield the answer text as it streams in."""
    with client.beta.messages.stream(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        output_config={"effort": "medium"},
        # Server-side refusal fallback: if the model declines, the API retries on a fallback model.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": build_user_message(subject, unit, question)}],
    ) as stream:
        yield from stream.text_stream
        final = stream.get_final_message()
    if final.stop_reason == "refusal":
        yield "\n\n_The model declined to answer this question._"
    elif final.stop_reason == "max_tokens":
        yield "\n\n_Answer truncated: try a narrower question._"


st.set_page_config(page_title="Syllabus GPT - by Shravan", page_icon="📚")
st.title("AI Syllabus Bot 🤖")
st.subheader("Pick the Subject")
subject = st.radio("Subjects", subjects)

st.write(f"### Syllabus of {subject}")
syllabus = syllabus_dict[subject]
with st.expander("Show Units"):
    for unit in syllabus:
        st.write(f"#### {unit}")
        st.write(syllabus[unit])
st.subheader("Pick the Unit")
selected_unit = st.radio("Unit", list(syllabus.keys()))

st.write("You can either pick a pre-written prompt or write/modify your own prompt to query the selected unit.")
st.caption(f"The response will be based on the following {subject}, {selected_unit}")
st.subheader("Pick the Guide")
guide = st.radio("Guide", list(GUIDE_TEMPLATES.keys()))
st.subheader("Write the Prompt")
text_in = st.text_area("Prompt", guide_prompt(guide, subject, selected_unit))

if st.button("Ask the AI"):
    if not text_in.strip():
        st.warning("Write a question first.")
    else:
        try:
            st.write_stream(stream_answer(make_client(), subject, selected_unit, text_in))
        except anthropic.AuthenticationError:
            st.error("Invalid or missing Anthropic credentials. Set `apikey` in .streamlit/secrets.toml or ANTHROPIC_API_KEY.")
        except anthropic.RateLimitError:
            st.error("Rate limited by the Anthropic API. Wait a moment and try again.")
        except anthropic.APIStatusError as e:
            st.error(f"Anthropic API error {e.status_code}: {e.message}")
        except anthropic.APIConnectionError:
            st.error("Could not reach the Anthropic API. Check your connection.")
        except anthropic.AnthropicError as e:
            st.error(f"Could not call Claude: {e}")

hide_streamlit_style = """
                    <style>
                    #MainMenu {visibility: hidden;}
                    footer {visibility: hidden;}
                    footer:after {
                    content:'Made with Passion by Shravan Revanna';
                    visibility: visible;
                    display: block;
                    position: relative;
                    padding: 15px;
                    top: 2px;
                    }
                    </style>
                    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
