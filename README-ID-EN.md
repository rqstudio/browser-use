# Browser Use — Easy-to-Understand Guide / Panduan yang Mudah Dipahami

## English

### What is Browser Use?

Browser Use is an open-source browser agent framework. You describe a task in plain language, and an AI model carries it out in a real browser: opening pages, clicking, filling in forms, and extracting data. It can run with a local browser and a model of your choice, or through the Browser Use cloud service.

### Install

Python 3.11 or newer is required. The project recommends pinning the exact version, because releases move fast and can break APIs.

```bash
pip install 'browser-use==1.0.12'
```

### Run a task with a local browser and your own model

```python
from browser_use import Agent, Browser, ChatOpenAI

agent = Agent(
    "Find the number of stars of the browser-use repo",
    llm=ChatOpenAI("your-model-name"),
    browser=Browser("chromium"),  # a fresh local browser
)
print(agent.run_sync().final_result())
```

Replace `your-model-name` with a model your API key can access. The matching API key is read from your environment, for example `OPENAI_API_KEY`.

### Good to know

- `Browser("chromium")` starts a fresh local browser with its own temporary profile.
- Without a local browser and model, the default setup uses the Browser Use cloud service, which is a paid hosted service.
- Restrict the agent to the sites it needs, for example with `allowed_domains`, and never give it passwords or payment details in the task text.

---

## Bahasa Indonesia

### Apa itu Browser Use?

Browser Use adalah framework browser agent open source. Tugas ditulis dalam bahasa biasa, lalu model AI menjalankannya di browser sungguhan: membuka halaman, mengklik, mengisi formulir, dan mengambil data. Alat ini bisa dijalankan dengan browser lokal dan model pilihan sendiri, atau lewat layanan cloud Browser Use.

### Instalasi

Dibutuhkan Python 3.11 atau yang lebih baru. Proyek ini menyarankan mengunci versi yang persis, karena rilisnya bergerak cepat dan bisa mengubah API.

```bash
pip install 'browser-use==1.0.12'
```

### Menjalankan tugas dengan browser lokal dan model sendiri

```python
from browser_use import Agent, Browser, ChatOpenAI

agent = Agent(
    "Find the number of stars of the browser-use repo",
    llm=ChatOpenAI("your-model-name"),
    browser=Browser("chromium"),  # browser lokal baru
)
print(agent.run_sync().final_result())
```

Ganti `your-model-name` dengan model yang bisa diakses API key Anda. API key yang sesuai dibaca dari environment, misalnya `OPENAI_API_KEY`.

### Perlu diketahui

- `Browser("chromium")` memulai browser lokal baru dengan profil sementara sendiri.
- Tanpa browser lokal dan model sendiri, pengaturan bawaan memakai layanan cloud Browser Use, yaitu layanan berbayar.
- Batasi agent hanya ke situs yang dibutuhkan, misalnya dengan `allowed_domains`, dan jangan pernah memberikan kata sandi atau data pembayaran di teks tugas.
