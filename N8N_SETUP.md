# Phase 1: "AI Agent Idea" lead agent in n8n

When someone fills in the contact form on the landing page, this n8n agent:

1. Receives the form data (Webhook)
2. Writes **3 AI agent ideas tailored to their business** and **scores the lead** Hot, Warm or Cold (AI Agent + OpenAI + Structured Output Parser)
3. **Sends the ideas back to the website** right away, so the visitor sees them on the page
4. **Saves the lead** to a Google Sheet (your mini CRM)
5. **Emails the ideas** to the visitor, if they entered an email address (Gmail)
6. **Alerts you** by email for Hot and Warm leads (Gmail)

```
Form ─► Webhook ─► Settings ─► Clean Lead Data ─► AI Agent ─► Prepare Lead Record ─► Reply to website
                                                    │  ▲                                  │
                                         OpenAI ────┘  └── Output Parser                  ▼
                                                                                 Save to Google Sheet
                                                                                   │            │
                                                                             Has email?   Hot or Warm?
                                                                                   ▼            ▼
                                                                          Email the lead   Alert you
```

## What you need

- An n8n account: n8n Cloud (free trial) or self-hosted. The website must be able to reach it over the internet, so `localhost` n8n won't work with Streamlit Cloud.
- An OpenAI API key (https://platform.openai.com/api-keys)
- A Google account (for Google Sheets and Gmail)

## Step 1: Create the Google Sheet

1. Create a new Google Sheet, for example "AI Agent Leads".
2. Rename the first tab (bottom left) to **Leads**.
3. Paste these headers into row 1, one per column, A to L:

```
Lead ID | Submitted At | Name | Contact | Business | Industry | Interests | Message | Lead Score | Score Reason | AI Agent Ideas | Status
```

4. Copy the sheet's URL from the browser.

## Step 2: Import the workflow

1. In n8n, click **Create workflow** (or **+ > Workflow**).
2. Click the **⋯** menu at the top right, then **Import from File**, and choose `n8n/ai-agent-idea-lead-agent.json`.
   (Or open the JSON file, copy everything, and paste it straight onto the empty canvas with Ctrl+V.)
3. Click **Save**.

## Step 3: Edit the settings

Open the **Settings (edit me)** node and change:

| Field | What to put |
|---|---|
| brand | Your studio name |
| owner_name | Your name (used to sign the emails) |
| owner_email | Where lead alerts should go |
| booking_link | Optional. Leave empty for now: the email asks the lead to reply with a good time for a call. Add a Calendly link later. |
| whatsapp_link | Optional. Leave empty to leave WhatsApp out of the email. Later: `https://wa.me/<country code><number>` |

## Step 4: Connect credentials

Nodes with a red warning need a credential. Open each one, choose **Create new credential** and follow the prompts:

- **OpenAI Chat Model**: paste your OpenAI API key. Pick a model from the list. A "mini" or "nano" model is cheaper and fine for this job.
- **Save Lead to Google Sheet**: sign in with Google, paste your sheet URL into **Document** (By URL), and make sure **Sheet** is `Leads`.
- **Email Ideas to Lead** and **Alert Owner**: sign in with Google for Gmail. Create the credential once and select it in both nodes.

## Step 5: Test it

1. Open the **Lead Form Webhook** node and click **Listen for test event**.
2. Copy the **Test URL** and send a test lead. In PowerShell:

```powershell
$body = @{ name="Priya Sharma"; contact="your-own-email@gmail.com"; business="Sweet Crumbs Bakery"; industry="Bakery & Cake Shop"; interests=@("Customer Support Agent","Appointment Booking Agent"); message="I spend hours answering the same WhatsApp questions about cake prices and orders" } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "PASTE_TEST_URL_HERE" -ContentType "application/json" -Body $body
```

3. You should get back 3 agent ideas, see a new row in the sheet, receive the ideas email and, for a Hot or Warm lead, an alert email.

## Step 6: Go live and connect the landing page

1. Toggle the workflow to **Active** (top right). From now on use the **Production URL** (it has `/webhook/`, not `/webhook-test/`).
2. **Locally:** copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste the Production URL:
   ```toml
   N8N_WEBHOOK_URL = "https://your-n8n-instance.app.n8n.cloud/webhook/ai-agent-idea"
   ```
3. **On Streamlit Cloud:** open your app, then **⋮ > Settings > Secrets**, paste the same line, and click **Save**.
4. Submit the form on your site. The visitor sees "here are 3 AI agent ideas for you" on the page.

`secrets.toml` is listed in `.gitignore`, so your webhook URL never goes to GitHub. Without the secret, the form still works in demo mode.

## Tips and next steps

- **Tune the agent's voice:** edit the **System Message** in the AI Agent node (Options > System Message).
- **Prefer Telegram or WhatsApp alerts?** Replace the **Alert Owner** node with a Telegram node.
- **Protect the webhook:** in the Webhook node set Authentication to **Header Auth**, then send the same header from `app.py`.
- **Phase 2:** a chat assistant on the website, using an n8n AI Agent with memory and a Chat Trigger.
