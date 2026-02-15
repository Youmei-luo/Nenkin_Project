\# Nenkin Project



A Python-based tool that scrapes Japanese pension-related web pages, builds a knowledge base, and answers user questions using the collected information.



This project demonstrates a simple pipeline:



> Web → Text → Knowledge Base → Q\&A



---



\## Overview



The project performs the following steps:



1\. Scrape public pension information pages

2\. Convert raw text into a structured knowledge base

3\. Answer questions based on the collected data



---



\## Project Structure



```

Nenkin\_Project/

&nbsp;├ nenkin\_scraiping.py   # Web scraping

&nbsp;├ make\_kb.py            # Knowledge base generation

&nbsp;├ qa\_bot.py             # Question answering interface

&nbsp;├ kb.txt                # Knowledge data

&nbsp;├ nenkin\_result.txt     # Scraped raw text

&nbsp;└ requirements.txt      # Dependencies

```



---



\## Requirements



\* Python 3.10 or higher



---



\## Setup



\### Create virtual environment (recommended)



```

python -m venv venv

venv\\Scripts\\activate

```



\### Install dependencies



```

pip install -r requirements.txt

```



---



\## Usage



\### 1. Scrape data



```

python nenkin\_scraiping.py

```



This generates:



```

nenkin\_result.txt

```



---



\### 2. Build knowledge base



```

python make\_kb.py

```



This updates:



```

kb.txt

```



---



\### 3. Ask questions



```

python qa\_bot.py

```



Enter a question in the console and the system will return an answer based on the knowledge base.



---



\## Notes



\* Respect website terms of service before scraping

\* Avoid excessive requests

\* Intended for educational and research purposes only



---



\## Technologies Used



\* Python

\* Web scraping

\* Text processing

\* Retrieval-based Q\&A



---



\## License



MIT License



