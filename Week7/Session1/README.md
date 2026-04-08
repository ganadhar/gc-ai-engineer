# Week 7 — Azure AI Language Services

Hands-on demos for Azure AI Language Service covering Conversational Language Understanding (CLU) and Text Analytics.

---

## Setup

### 1. Install dependencies

```bash
pip install azure-ai-textanalytics azure-ai-language-conversations
```

### 2. Add your credentials

The instructor will share the **endpoint** and **key** at the start of class. Open each script and replace the placeholder values at the top of the file.

Most scripts (5–11) look like this:

```python
endpoint = "YOUR_ENDPOINT_HERE"
key      = "YOUR_KEY_HERE"
```

The CLU trainer scripts (1–2) look slightly different — the key is wrapped in `AzureKeyCredential`:

```python
endpoint   = "YOUR_ENDPOINT_HERE"
credential = AzureKeyCredential("YOUR_KEY_HERE")
```

In both cases, replace `YOUR_ENDPOINT_HERE` and `YOUR_KEY_HERE` with the values provided.

> **Note:** It is the **same endpoint and key** for all 11 scripts — they all connect to the same Azure Language Service resource. Some scripts use the variable names `prediction_endpoint` / `prediction_key` instead of `endpoint` / `key`, but the values you paste in are identical.

---

## Scripts — run in this order

### Part 1: Conversational Language Understanding (CLU)

> Scripts 1 & 2 train and deploy a custom NLU model to Azure. Run them **once** before running 3 & 4.

| # | Script | What it does |
|---|---|---|
| 1 | `1_CLU_Trainer_Menu.py` | Creates, trains, and deploys the **Menu** CLU project (Send intent + Contact entity) |
| 2 | `2_CLU_Trainer_GetTimeAndSend.py` | Creates, trains, and deploys the **GetTimeAndSend** CLU project (GetTime + Send intents, Location + Contact entities) |
| 3 | `3_CLU_Client_Menu.py` | Sends a hardcoded query to the Menu model and prints the predicted intent and entity |
| 4 | `4_CLU_Client_GetTimeAndSend.py` | Interactive loop — type natural language commands, get back intents and take real actions (e.g. returns current time for a city) |

```bash
python Week7/1_CLU_Trainer_Menu.py
python Week7/2_CLU_Trainer_GetTimeAndSend.py
python Week7/3_CLU_Client_Menu.py
python Week7/4_CLU_Client_GetTimeAndSend.py
```

---

### Part 2: Text Analytics

> No training needed — these call the Azure Language API directly.

| # | Script | What it does |
|---|---|---|
| 5 | `5_LanguageDetection.py` | Detects the language of a given text |
| 6 | `6_KeyPhraseExtraction.py` | Extracts key topics and phrases from text |
| 7 | `7_NamedEntityRecognition.py` | Identifies and labels named entities (people, places, dates, etc.) |
| 8 | `8_LinkedEntityRecognition.py` | Recognises entities and links them to Wikipedia data sources |
| 9 | `9_PIIDetection.py` | Detects and redacts Personally Identifiable Information (PII) |
| 10 | `10_SentimentAnalysis.py` | Analyses sentiment (positive/neutral/negative) with opinion mining |
| 11 | `11_ExtractiveSummarization.py` | Extracts the most important sentences from a long document |

```bash
python Week7/5_LanguageDetection.py
python Week7/6_KeyPhraseExtraction.py
python Week7/7_NamedEntityRecognition.py
python Week7/8_LinkedEntityRecognition.py
python Week7/9_PIIDetection.py
python Week7/10_SentimentAnalysis.py
python Week7/11_ExtractiveSummarization.py
```
