---
title: Product Reality Check
emoji: 🛍️
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.32.0
python_version: 3.12
app_file: app.py
pinned: false
---

# Product Reality Check

Gradio MVP for collecting product research requests and preparing a WhatsApp
message (`wa.me`) for the user to send manually.

## Configure WhatsApp destination

In your Hugging Face Space:

1. Open **Settings**.
2. Find **Variables and secrets** / **Variables**.
3. Add a variable:
   - Name: `WHATSAPP_NUMBER`
   - Value: your WhatsApp number in international format, digits only.
   - Example: `6281234567890` (no `+`, no leading local `0`).

You can also replace the fallback value in `app.py`.

## Hardware

Select **ZeroGPU** in the Space hardware settings if you specifically want
to host this Space on ZeroGPU. This application does not perform GPU inference,
so it does not call `spaces.GPU` and does not consume GPU quota for form
validation or WhatsApp link generation.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

## Important behavior

- The form requires product name, purchase goal, and user consent.
- The app creates a request ID and a structured Research Brief.
- The browser opens WhatsApp with a prefilled message.
- The user must press **Send** in WhatsApp. `wa.me` cannot silently send
  a message on the user's behalf.
- No database or persistent request storage is included.
