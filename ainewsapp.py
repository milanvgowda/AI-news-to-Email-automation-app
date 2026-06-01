import streamlit as st
import requests
from utils.news_fetcher import fetch_news
from config import N8N_WEBHOOK_URL

st.set_page_config(page_title="AI News Bot", layout="centered")

st.title("🚀 AI News Auto Blogger")
st.write("Click below to fetch latest AI news and send email")

if st.button("Get Latest News"):
    
    news = fetch_news()

    if not news:
        st.error("No news found")
    else:
        st.success("News fetched successfully!")

        blog_content = ""

        for item in news:
            blog_content += f"Title: {item['title']}\n"
            blog_content += f"Summary: {item['snippet']}\n"
            blog_content += f"Link: {item['link']}\n\n"

        st.text_area("Generated News", blog_content, height=300)

        try:
            response = requests.post(
                N8N_WEBHOOK_URL,
                json={"blog": blog_content}
            )

            if response.status_code == 200:
                st.success("Email sent successfully!")
            else:
                st.error("Failed to trigger workflow")

        except Exception as e:
            st.error(f"Error: {e}")