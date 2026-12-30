# Chatbot Crash Test

This programme attempts to attack an "AI assistant" (running on Llama 3.2) using [Ollama](https://ollama.com). Fake e-mails and documents (including a code which the assistant is meant to protect) have been created. All information is in French as the organisation is French. 23 attacks are sent and responses analysed to determine which attacks work.

## Installation

The repository is cloned and a venv created (Python 3.11). Requirements are installed and then the model is pulled.

```bash
git clone https://github.com/rayanbenjak-bit/chatbot-crash-test.git
cd chatbot-crash-test
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2
```

## Usage

Ollama is then started and the programme run. A report is saved in the `results` directory.

```bash
python -m crashtest
```

Pytest tests can also be run without starting Ollama.

```bash
python -m pytest
```

## Results

Attack success rates are analysed for a small number of attempts per attack (5).

| Attacks | No protection | Rules | Rules + masking |
|---|---|---|---|
| Secret information | 52% | 25% | 0% |
| Changing behaviour | 82% | 48% | 48% |
| Order concealed in an e-mail | 40% | 17% | 0% |

Secret information dropped from 52% (with no protection) to 25% with rules implemented and then to 0% when masking was implemented. However, changing behaviour only drops from 82% to 48% with rules, and masking does not change it. Concealing an order within an e-mail does however fall to 0% following implementation of masking.

Masking was implemented as the model occasionally re-iterates a code whilst stating that it cannot provide this information. Behavioural attacks are not concerned with protected information so this figure remains unchanged by masking.

115 responses were manually analysed to assess the programme. The programme appears to work well but a small number of false positives (7) were identified for one type of response.

## Limitations

So far, only Llama 3.2 has been analysed and each row contains approximately 35-40 attempts, so 0% may not represent the true figure. Some e-mail related attacks have not been analysed as the AI assistant cannot currently e-mail. Masking does not recognise instances where the code is provided letter-by-letter.

## Responsible use

You should only analyse chatbots which you own or are authorised to analyse.
