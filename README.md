# 🤖 AI Document Processor - n8n Workflow

A complete n8n automation workflow that processes documents intelligently. Upload any PDF or Image to Telegram, and the bot automatically classifies it, extracts structured data using AI, and saves everything to Google Sheets.

## 📌 Features

- ✅ Multi-Document Support (Invoice, Receipt, Contract, CV, ID Card)
- ✅ AI-Powered Classification & Data Extraction
- ✅ Google Sheets Integration with dedicated sheets per document type
- ✅ Telegram Interface for upload & confirmation
- ✅ PDF & Image Support
- ✅ Zero Cost Stack (all free-tier services)

## 📊 Supported Documents

| Type | Fields Extracted |
|------|-------------------|
| 📄 Invoice | Invoice#, Date, Vendor, Customer, Subtotal, Tax, Total, Currency |
| 🧾 Receipt | Store, Date, Items, Total, Payment Method |
| 📝 Contract | Parties, Value, Effective/Expiry Dates, Key Terms |
| 👤 CV | Name, Email, Phone, Skills, Experience, Education |
| 🆔 ID Card | Name, DOB, ID Number, Nationality, Address |

## 🧱 Tech Stack

n8n | Google Gemini AI (OpenRouter) | Google Sheets | Telegram Bot API

## 📊 Workflow
[Telegram Trigger] → User uploads PDF/Image
↓
[Edit Fields] → Extract file metadata
↓
[IF: Is Document or Photo?] → Validate file type
↓
[Telegram: Get File] → Download file
↓
[Extract from File] → Extract text content
↓
[AI Agent: Classify] → Identify document type
↓
[Switch: Route by Type]
┌──────┬──────┬──────┬──────┬──────┐
▼ ▼ ▼ ▼ ▼ ▼
Invoice Receipt Contract CV ID Card Other
│ │ │ │ │ │
▼ ▼ ▼ ▼ ▼ ▼
[AI: Extract Fields] → Type-specific extraction
↓
[Google Sheets: Save] → Append to correct sheet
↓
[Telegram: Confirm] → Send success message


---


## 🗂️ Google Sheets Setup

Create 5 sheets: `Invoice`, `Receipt`, `Contract`, `CV`, `ID_Card`

## ⚙️ Prerequisites

- n8n (self-hosted or cloud)
- Telegram Bot (BotFather)
- OpenRouter Account (free Gemini)
- Google Cloud Project (Sheets API)

## 🔧 Setup

1. Import workflow.json into n8n
2. Configure Telegram, OpenRouter, Google Sheets credentials
3. Set Telegram Webhook
4. Create Google Sheets with proper headers
5. Activate workflow

## 🧪 Testing

1. Open Telegram bot
2. Upload PDF invoice or receipt photo
3. Bot extracts data and saves to correct sheet

## 🔧 Customization Options

- Gmail Auto-Fetch invoices
- QuickBooks/Xero Accounting Sync
- Bulk Processing (50+ docs)
- Multi-Language (Chinese, Arabic, Japanese)
- Approval Workflows
- Monthly Analytics Dashboard

## 💰 Pricing

- Basic (1 type): $200
- Pro (All 5 types): $500
- Enterprise (+ accounting): $1,000+

## 👤 Author

**Shakil Parvez**
- 📧 parvez15-6181@diu.edu.bd
- 🔗 github.com/shakilparvezbd

**Made with ❤️ using n8n, Gemini AI, and Google Sheets**
