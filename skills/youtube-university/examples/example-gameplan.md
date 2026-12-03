# YouTube University Gameplan
## Source: [How to Build an AI Automation Agency in 2025](https://www.youtube.com/watch?v=EXAMPLE)
## Created: 2026-03-25
## Personalized for: Building a side income with AI automation services ($0 budget start)

---

## Executive Summary
This gameplan walks you through launching an AI automation agency from scratch, based on the source tutorial. Since you're a complete beginner with no budget, we use exclusively free tools and focus on landing your first client within 4 weeks before investing in paid tools.

## Prerequisites Checklist
- [ ] Create a free n8n cloud account, or self-host with Docker
- [ ] Create a free Airtable account for your CRM
- [ ] Set up a free Calendly account for booking discovery calls
- [ ] Create a professional Gmail account for your agency

---

## Phase 1: Foundation and Learning. Estimated: 5 to 7 days
### Why this phase matters
Before offering automation services, you need hands-on experience building at least 3 workflows so you can speak confidently with potential clients.

### Steps
- [ ] **Step 1.1**: Install n8n locally using Docker
  - Command: `docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n`
  - Expected Result: n8n accessible at http://localhost:5678
  - Gotcha: Make sure Docker Desktop is running first

- [ ] **Step 1.2**: Complete the n8n beginner tutorial (3 starter workflows)
  - Action: Follow n8n.io/learn. Build the Email Trigger, Webhook, and Scheduled workflows
  - Expected Result: 3 working workflows in your n8n instance
  - Gotcha: Don't skip the error handling section. Clients will judge you on reliability.

- [ ] **Step 1.3**: Build a portfolio automation (lead scraping, then enrichment, then outreach)
  - Action: Create a workflow that scrapes Google Maps for local businesses, enriches with email, and drafts personalized outreach
  - Expected Result: A demo-ready workflow you can show prospects
  - Gotcha: Use the free tier of Hunter.io for email enrichment (50 requests per month)

### Phase 1 Checkpoint
You should have n8n running with 4+ workflows, including 1 portfolio piece you can demo to potential clients.

---

## Phase 2: Agency Setup. Estimated: 3 to 4 days
### Why this phase matters
You need to look professional before reaching out to clients, even if you're just starting out.

### Steps
- [ ] **Step 2.1**: Create a simple landing page
  - Command: Create a single-page site using Carrd.co (free tier)
  - Expected Result: A live URL with your agency name, services, and a booking link
  - Gotcha: Keep it simple. 1 page, 3 sections: Hero, Services, Book a Call

- [ ] **Step 2.2**: Set up your CRM in Airtable
  - Action: Create a base with tables: Leads, Clients, Projects, Invoices
  - Expected Result: A tracking system for your pipeline
  - Gotcha: Don't over-engineer this. You can improve it after your first client.

### Phase 2 Checkpoint
You have a live website, a CRM, and a booking system. You're ready to find clients.

---

## Resources
### Recommended (from video)
| Resource | Type | Cost | Link |
|----------|------|------|------|
| n8n | Automation platform | Free (self-hosted) | n8n.io |
| Paid AI automation community | Community | $99/mo | (link from the video) |
| Make.com | Automation platform | $9/mo+ | make.com |

### Free Alternatives
| Instead of | Use | Why | Link |
|------------|-----|-----|------|
| Paid community ($99/mo) | n8n Community Forum + Discord | Active community, free forever | community.n8n.io |
| Make.com ($9/mo) | n8n self-hosted | More powerful, completely free | n8n.io |
| Calendly Pro ($12/mo) | Cal.com (open source) | Same features, self-hostable | cal.com |

---

## Execution Notes
- This gameplan is designed to be executed step-by-step.
- Each checkbox item is an atomic task.
- Run prerequisites first, then proceed phase by phase.
- If a step fails, troubleshoot before continuing.
- Mark each item complete as you go.
