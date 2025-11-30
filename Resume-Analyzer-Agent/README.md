# README.md

# Resume Analyzer

This project allows you to:

- Upload a Resume (PDF)
- Analyze Resume Summary, Skill Gaps, and Future Roadmap using grok AI


# 💪 Full Setup Instructions

## 1. Clone the Repository

```bash
git clone <your-repo-link>
cd resume_job_fetcher_project
```

## 2. Create Conda Virtual Environment (Recommended)

```bash
conda create -n resume_fetcher_env python=3.10
conda activate resume_fetcher_env
```

## 3. Install Required Packages

Using pip:

```bash
pip install -r requirements.txt
```

requirements.txt contains:

- streamlit
- pymupdf
- euriai
- python-dotenv
- apify-client
- fastmcp

Alternatively, using UV:

Install UV on Windows Powershell:

```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Install requirements:

```bash
uv pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create a `.env` file:

```plaintext
EURI_API_KEY=your_real_euri_api_key_here
APIFY_API_TOKEN=your_real_apify_api_token_here
```

## 5. Run the Streamlit App

```bash
streamlit run app.py
```

# 📆 Project Structure

```plaintext
resume_job_fetcher_project/
├── app.py          # Streamlit frontend app
├── mcp_server.py   # FastMCP server exposing job fetchers
├── requirements.txt
├── README.md
└── .env            # API keys configuration
```

# 🌟 Technology Stack

| Component              | Technology                       |
| :--------------------- | :------------------------------- |
| Resume Analysis        | EURI AI (GPT-4.1-nano)           |
| Frontend               | Streamlit                        |
| Environment Management | Conda / UV                       |

# 📃 Important Links

- [GROQ API Documentation]([https://api.euron.one/docs](https://console.groq.com/))
- [Apify API Documentation](https://docs.apify.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [UV Installation Guide](https://docs.astral.sh/uv/getting-started/installation/#__tabbed_1_2)


# 🔫 Quick Commands Summary

| Task                 | Command                                                                       |
| :------------------- | :---------------------------------------------------------------------------- |
| Create Conda Env     | `conda create -n resume_fetcher_env python=3.10`                            |
| Activate Env         | `conda activate resume_fetcher_env`                                         |
| Install Packages     | `pip install -r requirements.txt` or `uv pip install -r requirements.txt` |
| Run App              | `streamlit run app.py`                                                      |


# 💪 Conclusion

- Resume Analyzer 
- Modular, scalable, and professional setup

# 🚀 Let's Build Smarter Applications Faster with AI, groq, M & Streamlit!

