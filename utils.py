import requests
import streamlit as st

API_URL = "https://router.huggingface.co/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {st.secrets['HF_TOKEN']}",
    "Content-Type": "application/json"
}

def query_model(message):
    payload = {
        "model": "meta-llama/Llama-3.1-8B-Instruct",
        "messages": [
            {"role": "user", "content": message}
        ],
        "temperature": 0.3,
        "max_tokens": 700
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        return f"API Error {response.status_code}: {response.text}"

    data = response.json()

    return data["choices"][0]["message"]["content"]
