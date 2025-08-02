import gradio as gr
from scraper import scrape_facebook_ads

def process_url(url):
    result = scrape_facebook_ads(url)
    return result

with gr.Blocks() as demo:
    with gr.Row():
        url_input = gr.Textbox(label="Facebook Ads Library URL", placeholder="Introduce la URL...")
        output_text = gr.Textbox(label="Resultado")
    with gr.Row():
        submit_btn = gr.Button("Scrapear")
        submit_btn.click(fn=process_url, inputs=url_input, outputs=output_text)

demo.launch()