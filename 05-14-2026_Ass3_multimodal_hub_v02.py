"""
Multimodal AI Hub — Streamlit Web Application
Based exactly on: Multimodal_llm.ipynb + multimodal_llm_mistral_deepseek.ipynb

Models (exactly as in notebooks):
  - Text Summary / Sentiment : gpt-3.5-turbo (OpenAI), gemini-2.5-flash (Google)
  - Translation              : mistralai/mistral-nemo via OpenRouter (parameterized {language})
  - Image to Text            : gemini-2.5-flash Vision (HumanMessage + image_url)
  - Video to Text            : gemini-2.5-flash Media  (HumanMessage + media/base64)
"""

import streamlit as st
import base64
import os
from dotenv import load_dotenv

st.set_page_config(page_title="Multimodal AI Hub", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")
load_dotenv()

# API Keys — exactly as Multimodal_llm.ipynb cell 2
open_api_key    = os.getenv("OPENAI_API_KEY")
groq_key        = os.getenv("GROQ_API_KEY")
open_router_key = os.getenv("OPENROUTER_API_KEY")
google_api_key  = os.getenv("GOOGLE_API_KEY")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Google+Sans:wght@400;600&family=Google+Sans:wght@300;400;500;600&display=swap');
:root{--bg:#0d0d14;--card:#13131f;--input:#1a1a2e;--border:#2a2a45;
 --cyan:#00e5ff;--green:#00ff9d;--:#a855f7;--orange:#ff6b35;--text:#dde1f0;--muted:#5a5a80;--r:10px;}
html,body,[data-testid="stAppViewContainer"]{background:var(--bg)!important;color:var(--text)!important;font-family:'Google Sans',sans-serif;}
[data-testid="stSidebar"]{background:var(--card)!important;border-right:1px solid var(--border);}
.hero{padding:2.2rem 0 1.4rem;text-align:center;border-bottom:1px solid var(--border);margin-bottom:1.8rem;}
.hero h1{font-family:'Google Sans',monospace;font-size:2.6rem;font-weight:600;
 background:linear-gradient(120deg,var(--cyan),var(--green),var(--green));
 -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin:0 0 .4rem;letter-spacing:-1px;}
.hero p{color:var(--muted);font-size:.82rem;letter-spacing:2.5px;text-transform:uppercase;margin:0;}
.badge{display:inline-block;font-family:'Google Sans',monospace;font-size:.63rem;letter-spacing:1px;padding:.22rem .7rem;border-radius:20px;margin-bottom:1rem;}
.badge-g{background:rgba(0,229,255,.08);border:1px solid var(--cyan);color:var(--cyan);}
.badge-o{background:rgba(0,255,157,.08);border:1px solid var(--green);color:var(--green);}
.badge-m{background:rgba(168,85,247,.08);border:1px solid var(--green);color:var(--green);}
.out{background:var(--card);border:1px solid var(--border);border-left:3px solid var(--cyan);
 border-radius:var(--r);padding:1.4rem 1.6rem;margin-top:1.2rem;font-size:.93rem;line-height:1.75;white-space:pre-wrap;}
.lbl{font-family:'Google Sans',monospace;font-size:.63rem;color:var(--cyan);letter-spacing:2px;text-transform:uppercase;display:block;margin-bottom:.6rem;}
.key-row{display:flex;gap:.5rem;flex-wrap:wrap;margin-bottom:.8rem;}
.ok{background:rgba(0,255,157,.1);border:1px solid var(--green);color:var(--green);font-family:'Google Sans',monospace;font-size:.63rem;padding:.2rem .6rem;border-radius:20px;}
.bad{background:rgba(255,107,53,.1);border:1px solid var(--orange);color:var(--orange);font-family:'Google Sans',monospace;font-size:.63rem;padding:.2rem .6rem;border-radius:20px;}
.stButton>button{background:linear-gradient(135deg,var(--cyan),var(--green))!important;color:#000!important;
 font-family:'Google Sans',monospace!important;font-weight:600!important;font-size:.75rem!important;
 letter-spacing:1.2px!important;border:none!important;border-radius:8px!important;width:100%;padding:.55rem 0!important;}
.stTextArea textarea,.stTextInput input{background:var(--input)!important;border:1px solid var(--border)!important;color:var(--text)!important;border-radius:8px!important;}
.stSelectbox>div>div{background:var(--input)!important;border-color:var(--border)!important;color:var(--text)!important;}
.stTabs [data-baseweb="tab-list"]{background:var(--card)!important;border-radius:8px;padding:4px;gap:4px;}
.stTabs [data-baseweb="tab"]{background:transparent!important;color:var(--muted)!important;font-family:'Google Sans',monospace!important;font-size:.72rem!important;letter-spacing:1px!important;}
.stTabs [aria-selected="true"]{background:var(--input)!important;color:var(--cyan)!important;}
hr{border-color:var(--border)!important;}
[data-testid="stSidebar"] p,[data-testid="stSidebar"] label{color:var(--text)!important;}
</style>""", unsafe_allow_html=True)

st.markdown("""<div class="hero">
  <h1> Multimodal AI Hub</h1>
  <p>Text · Sentiment · Text · Translation · Image · Video </p>
</div>""", unsafe_allow_html=True)

# Key status bar — mirrors notebook print("OPENAI_API_KEY loaded:", ...)
#keys = {"OPENAI_API_KEY":open_api_key,"GROQ_API_KEY":groq_key,"OPENROUTER_API_KEY":open_router_key,"GOOGLE_API_KEY":google_api_key}
#st.markdown('<div class="key-row">' + " ".join(
#    f'<span class="ok">✓ {k}</span>' if v else f'<span class="bad">✗ {k}</span>'
#    for k,v in keys.items()) + '</div>', unsafe_allow_html=True)

#if not any(keys.values()):
#    st.warning("Add API keys to your `.env` file.")
#    st.code("OPENAI_API_KEY=sk-...\nGROQ_API_KEY=gsk_...\nOPENROUTER_API_KEY=sk-or-v1-...\nGOOGLE_API_KEY=AIza...", language="bash")

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings"); st.divider()
    st.markdown("**Translation Language**")
    language = st.selectbox("lang",["Spanish","Hindi","Chinese","Telugu","Marathi","Odia"],label_visibility="collapsed")
    st.markdown("**Gemini Model**")
    gemini_model = st.selectbox("gem",["gemini-2.5-flash"],label_visibility="collapsed")
    st.markdown("**Mistral Model (OpenRouter)**")
    mistral_model = st.selectbox("mis",["mistralai/mistral-nemo"],label_visibility="collapsed")
    st.divider()
    st.markdown("""<div style='font-size:.68rem;color:#f2f5f5;font-family:Google Sans,monospace;line-height:2.1;'>
NOTEBOOK → APP<br><br>
📝 Summarize  → OpenAI + Gemini<br>
💬 Sentiment  → OpenAI + Gemini<br>
🌐 Translate  → Mistral <br>
🖼️ Image→Text → Gemini Vision<br>
🎬 Video→Text → Gemini Media</div>""", unsafe_allow_html=True)

tab1,tab2,tab3,tab4 = st.tabs(["📝  TEXT - SENTIMENT","🌐 TEXT - TRANSLATION","🖼️  IMAGE → TEXT","🎬  VIDEO → TEXT"])

# ── TAB 1: TEXT SUMMARY + SENTIMENT ──────────────────────────────────────────
with tab1:
    c1,c2 = st.columns(2)
    with c1: st.markdown('<span class="badge badge-o">MODEL: gpt-3.5-turbo (OpenAI)</span>',unsafe_allow_html=True)
    with c2: st.markdown(f'<span class="badge badge-g">MODEL: {gemini_model} (Gemini)</span>',unsafe_allow_html=True)

    input_text = st.text_area("Enter the text to summarize and analyze",
        placeholder="Paste any text — summarize or analyze sentiment...",height=180)
    task = st.radio("Task",["Summarize","Sentiment Analysis","Both"],horizontal=True)
    ca,cb = st.columns(2)
    with ca: run_oa = st.button("⚡ Run with OpenAI",key="t1oa")
    with cb: run_gm = st.button("🔵 Run with Gemini",key="t1gm")

    def run_text(llm, label):
        from langchain_core.prompts import PromptTemplate
        # From notebook
        summary_prompt = PromptTemplate.from_template("Write a smart summary within of the following text: \n\n{text}")
        sentiment_prompt = PromptTemplate.from_template(
            "Act as a neutral and unbiased sentiment analysis tool"
            "Categorize the text into exactly one of the following categories: Positive, Negative, or Neutral: \n\n"
            "Text: {text}\n\nSentiment:")
        if task in ("Summarize","Both"):
            out = (summary_prompt | llm).invoke({"text":input_text}).content
            st.markdown(f'<div class="out"><span class="lbl">{label} — Summary</span>{out}</div>',unsafe_allow_html=True)
        if task in ("Sentiment Analysis","Both"):
            out = (sentiment_prompt | llm).invoke({"text":input_text}).content
            st.markdown(f'<div class="out"><span class="lbl">{label} — Sentiment</span>{out}</div>',unsafe_allow_html=True)

    if run_oa:
        if not input_text.strip(): st.warning("Enter some text.")
        elif not open_api_key: st.error("OPENAI_API_KEY not set.")
        else:
            with st.spinner("Running OpenAI..."):
                try:
                    from langchain_openai import ChatOpenAI
                    run_text(ChatOpenAI(model="gpt-3.5-turbo",temperature=0.3,max_tokens=512,api_key=open_api_key),"OpenAI GPT-3.5")
                except Exception as e: st.error(f"OpenAI error: {e}")

    if run_gm:
        if not input_text.strip(): st.warning("Enter some text.")
        elif not google_api_key: st.error("GOOGLE_API_KEY not set.")
        else:
            with st.spinner(f"Running {gemini_model}..."):
                try:
                    from langchain_google_genai import ChatGoogleGenerativeAI
                    run_text(ChatGoogleGenerativeAI(model=gemini_model,temperature=0.3,google_api_key=google_api_key),f"Gemini {gemini_model}")
                except Exception as e: st.error(f"Gemini error: {e}")

# ── TAB 2: TRANSLATION (mistral_deepseek notebook) ────────────────────────────
with tab2:
    st.markdown(f'<span class="badge badge-m">MODEL: {mistral_model} via OpenRouter</span>',unsafe_allow_html=True)
    # input_text_translate = input("Enter the text to translate:")
    input_text_translate = st.text_area("Enter the text to translate",
        placeholder="Enter any text to translate...",height=160)
    st.info(f"🌐 Target language: **{language}** — change in sidebar")
    translate_btn = st.button(f"🌐 Translate to {language}",key="tbtn")

    if translate_btn:
        if not input_text_translate.strip(): st.warning("Enter some text.")
        elif not open_router_key: st.error("OPENROUTER_API_KEY not set.")
        else:
            with st.spinner(f"Translating to {language} via Mistral..."):
                try:
                    from langchain_core.prompts import PromptTemplate
                    from langchain_openai import ChatOpenAI
                    # Exactly as notebook
                    llm_mistral = ChatOpenAI(model=mistral_model,temperature=0,max_tokens=1024,
                        api_key=open_router_key,base_url="https://openrouter.ai/api/v1")
                    # prompt_translate — exactly as notebook
                    prompt_translate = PromptTemplate.from_template("Translate the following text to {language}: \n\n{text}")
                    chain_mistral = prompt_translate | llm_mistral
                    # output_mistral = chain_mistral.invoke({"text":..., "language":...})
                    output_mistral = chain_mistral.invoke({"text":input_text_translate,"language":language})
                    st.markdown(f'<div class="out"><span class="lbl">Mistral — {language} Translation</span>{output_mistral.content}</div>',unsafe_allow_html=True)
                except Exception as e: st.error(f"Mistral error: {e}")

# ── TAB 3: IMAGE → TEXT ───────────────────────────────────────────────────────
with tab3:
    st.markdown(f'<span class="badge badge-g">MODEL: {gemini_model} — Gemini Vision</span>',unsafe_allow_html=True)
    ci1,ci2 = st.columns([1,1],gap="large")
    with ci1:
        uploaded_image = st.file_uploader("Upload image",type=["jpg","jpeg","png","gif","webp"],key="iup")
        if uploaded_image: st.image(uploaded_image,use_container_width=True)
    with ci2:
        image_task = st.selectbox("Analysis Task",[
            "Analyze image and list column names",  # exact notebook use-case
            "Describe the image in detail",
            "Extract all text (OCR)",
            "Identify objects and locations",
            "Generate a social media caption",
            "Custom question",])
        cq = ""
        if image_task == "Custom question": cq = st.text_input("Your question:")
        analyze_img = st.button("🔍 Analyze Image",key="ibtn")

    if analyze_img:
        if not uploaded_image: st.warning("Upload an image.")
        elif not google_api_key: st.error("GOOGLE_API_KEY not set.")
        else:
            with st.spinner("Analyzing with Gemini Vision..."):
                try:
                    from langchain_google_genai import ChatGoogleGenerativeAI
                    from langchain_core.messages import HumanMessage
                    # image_to_base64() — from notebook
                    base64_image = base64.b64encode(uploaded_image.read()).decode("utf-8")
                    mime_type    = uploaded_image.type or "image/png"
                    # llm_img_txt_google — exactly as notebook
                    llm_img_txt_google = ChatGoogleGenerativeAI(model=gemini_model,temperature=0.05,google_api_key=google_api_key)
                    task_map = {
                        "Analyze image and list column names":
                            "Analyze the following image and provide list of column names. "
                            "Remove duplicates. Output a table with columns Content Type and Content Value. "
                            "Content Type: Report Title Name or Column Name. Content Value: actual text.",
                        "Describe the image in detail": "Describe this image in rich detail — subjects, colors, composition, mood.",
                        "Extract all text (OCR)": "Extract ALL text visible in this image. Format it cleanly.",
                        "Identify objects and locations": "List all objects with their approximate locations.",
                        "Generate a social media caption": "Write 3 engaging social media captions with hashtags.",
                        "Custom question": cq or "Describe this image.",
                    }
                    # image_analysis_prompt — exactly as notebook (multi-text + image_url)
                    image_analysis_prompt = HumanMessage(content=[
                        {"type":"text","text":"You are a helpful assistant."},
                        {"type":"text","text":task_map[image_task]},
                        {"type":"image_url","image_url":{"url":f"data:{mime_type};base64,{base64_image}"}}
                    ])
                    response_google = llm_img_txt_google.invoke([image_analysis_prompt])
                    st.markdown(f'<div class="out"><span class="lbl">Gemini Vision — {image_task}</span>{response_google.content}</div>',unsafe_allow_html=True)
                except Exception as e: st.error(f"Gemini Vision error: {e}")

# ── TAB 4: VIDEO → TEXT ───────────────────────────────────────────────────────
with tab4:
    st.markdown(f'<span class="badge badge-g">MODEL: {gemini_model} — Gemini Media (base64)</span>',unsafe_allow_html=True)
    cv1,cv2 = st.columns([1,1],gap="large")
    with cv1:
        uploaded_video = st.file_uploader("Upload video",type=["mp4","mov","avi","mkv","webm"],key="vup")
        if uploaded_video:
            st.video(uploaded_video)
            mb = uploaded_video.size/1024/1024
            st.caption(f"{uploaded_video.name} — {mb:.1f} MB")
            if mb > 50: st.warning("⚠️ Large file — may be slow.")
    with cv2:
        video_task = st.selectbox("Analysis Task",[
            "Describe the video",           # matches notebook default
            "Transcribe all speech",
            "Extract key events",
            "Custom question",])
        vq = ""
        if video_task == "Custom question": vq = st.text_input("Your question about the video:")
        analyze_vid = st.button("🎬 Analyze Video",key="vbtn")

    if analyze_vid:
        if not uploaded_video: st.warning("Upload a video.")
        elif not google_api_key: st.error("GOOGLE_API_KEY not set.")
        else:
            with st.spinner("Processing video with Gemini..."):
                try:
                    from langchain_google_genai import ChatGoogleGenerativeAI
                    from langchain_core.messages import HumanMessage
                    # video_to_base64() — from notebook
                    video_to_base64_string = base64.b64encode(uploaded_video.read()).decode("utf-8")
                    mime_type = uploaded_video.type or "video/mp4"
                    # llm_video_to_txt_google — exactly as notebook
                    llm_video_to_txt_google = ChatGoogleGenerativeAI(model=gemini_model,temperature=0.05,google_api_key=google_api_key)
                    task_map = {
                        "Describe the video":          "Describe what is happening in this video in detail.",
                        "Summarize video content":     "Comprehensive summary — main events and key points.",
                        "Transcribe all speech":       "Transcribe all speech and dialogue. Label speakers if multiple.",
                        "Describe scene-by-scene":     "Describe this video scene by scene noting transitions.",
                        "Extract key events":          "List key events with approximate timestamps.",
                        "Custom question":             vq or "Describe what is happening in this video.",
                    }
                    # video_analysis_prompt — exactly as notebook ("media" block, not image_url)
                    video_analysis_prompt = HumanMessage(content=[
                        {"type":"text","text":"You are a helpful assistant."},
                        {"type":"text","text":task_map[video_task]},
                        {"type":"media","data":video_to_base64_string,"mime_type":mime_type}
                    ])
                    response_google = llm_video_to_txt_google.invoke([video_analysis_prompt])
                    st.markdown(f'<div class="out"><span class="lbl">Gemini Media — {video_task}</span>{response_google.content}</div>',unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Gemini Video error: {e}")
                    st.info("Tip: Videos >20 MB — use Google File API (genai.upload_file) for better reliability.")

st.divider()
st.markdown("""<div style='text-align:center;color:#f2f5f5;font-family:Google Sans,monospace;font-size:.70rem;padding:.8rem 0;letter-spacing:1.5px;'>
MULTIMODAL AI HUB · Created by Pradeep Sahoo · 2026-05-14<br>
This is a simple multimodal AI hub that allows users to interact with different AI models for processing text, images, and video content.</div>""", unsafe_allow_html=True)
