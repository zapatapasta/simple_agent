# simple_agent

# 🛒 AI Shopping Agent — Intelligent Shopping Assistant

An intelligent shopping assistant built on **Agentic AI** for an e-commerce platform. The Agent understands user needs through natural conversation, makes decisions, selects the right tools, and performs real operations on the store.

> **Difference from a simple chatbot:** This Agent doesn't just return text — it **decides**, **selects tools**, and **performs real operations** (search, add to cart, compare, ...) through the store's API.

---

## 📋 Table of Contents

- [Introduction](#-introduction)
- [Base Store](#-base-store)
- [Features](#-features)
- [Architecture](#-architecture)
- [Tools](#-tools)
- [Installation & Run](#-installation--run)
- [Project Structure](#-project-structure)
- [Test Scenarios](#-test-scenarios)
- [Technologies](#-technologies)
- [Limitations & Future Improvements](#-limitations--future-improvements)
- [Documentation](#-documentation)

---

## 🎯 Introduction

**AI Shopping Agent** is an intelligent shopping assistant that:

- 🧠 **Understands user needs** — even with natural language and ambiguous requests
- 🤔 **Makes decisions** — which tool to call with which parameters
- 🔧 **Real Tool Calling** — not Mock, all connected to the real store API
- 💬 **Multi-turn Context** — understands "add the second one"
- 🔍 **Semantic Search** — with Qdrant + embedding (even with different words)
- 📊 **Smart Comparison** — structured comparison table
- 🛡️ **Error Handling** — out-of-stock product, ambiguous request, ...

---

## 🏪 Base Store

This project is built on an open-source e-commerce platform:

**🔗 [ecommerce-platform](https://github.com/body-emad1223/ecommerce-platform)**

| Feature | Description |
|---|---|
| **Stack** | Next.js + Express + Prisma + PostgreSQL + Redis |
| **API** | REST (`/api/v1/...`) + GraphQL (`/api/v1/graphql`) |
| **Swagger** | `http://localhost:5000/api-docs` |
| **Docker** | `docker compose up` |
| **Seed** | 10 products, 17 variants, 3 users |

### Store Setup

```bash
git clone https://github.com/body-emad1223/ecommerce-platform.git
cd ecommerce-platform/src

# Env files
cp .env.example .env
cp server/.env.example server/.env
cp client/.env.example client/.env.local

# Edit env (per store README)
# src/.env: POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB
# src/server/.env: DATABASE_URL, REDIS_URL, JWT_SECRET
# src/client/.env.local: NEXT_PUBLIC_API_URL_DEV, ...

# Run
docker compose up --build

# In a second terminal:
docker compose exec server npx prisma migrate deploy
docker compose exec server npm run seed



┌─────────────────────────────────────────┐
│  User (Browser / UI)                     │
└──────────────┬──────────────────────────┘
               │ HTTP
               ▼
┌─────────────────────────────────────────┐
│  Agent (Python + LangChain)              │
│  ┌─────────────────────────────────┐    │
│  │  LLM (Muse Ember / AvalAI)       │    │
│  │  - Need understanding            │    │
│  │  - Decision making               │    │
│  │  - Tool Calling                  │    │
│  └──────────────┬──────────────────┘    │
│                 │                        │
│  ┌──────────────▼──────────────────┐    │
│  │  Tools Layer (12 Tools)          │    │
│  │  - search_products               │    │
│  │  - semantic_search (Qdrant)      │    │
│  │  - get_product_details           │    │
│  │  - add_to_cart                   │    │
│  │  - ...                           │    │
│  └──────────────┬──────────────────┘    │
│                 │                        │
│  ┌──────────────▼──────────────────┐    │
│  │  Context Manager                 │    │
│  │  - history                       │    │
│  │  - last_products                 │    │
│  │  - session                       │    │
│  └─────────────────────────────────┘    │
└──────────────┬──────────────────────────┘
               │ httpx
               ▼
┌─────────────────────────────────────────┐
│  Store (localhost:5000)                  │
│  - REST API (/api/v1/...)                │
│  - GraphQL (/api/v1/graphql)             │
│  - PostgreSQL + Redis                    │
└─────────────────────────────────────────┘



Store Documentation
https://github.com/body-emad1223/ecommerce-platform

============================================================================================================================

# 🛒 AI Shopping Agent — دستیار خرید هوشمند

دستیار خرید هوشمند مبتنی بر **Agentic AI** برای فروشگاه اینترنتی. این Agent از طریق مکالمه طبیعی با کاربر، نیاز او را درک می‌کند، تصمیم می‌گیرد، ابزار مناسب را انتخاب می‌کند و عملیات واقعی فروشگاه را انجام می‌دهد.

> **تفاوت با چت‌بات ساده:** این Agent فقط پاسخ متنی نمی‌دهد — **تصمیم می‌گیرد**، **Tool انتخاب می‌کند**، و **عملیات واقعی** (جستجو، افزودن به سبد، مقایسه، ...) را از طریق API فروشگاه انجام می‌دهد.

---

## 📋 فهرست

- [معرفی](#-معرفی)
- [فروشگاه پایه](#-فروشگاه-پایه)
- [قابلیت‌ها](#-قابلیت‌ها)
- [معماری](#-معماری)
- [Toolها](#-toolها)
- [نصب و اجرا](#-نصب-و-اجرا)
- [ساختار پروژه](#-ساختار-پروژه)
- [سناریوهای تست](#-سناریوهای-تست)
- [تکنولوژی‌ها](#-تکنولوژی‌ها)
- [محدودیت‌ها و بهبودها](#-محدودیت‌ها-و-بهبودها)
- [مستندات](#-مستندات)

---

## 🎯 معرفی

**AI Shopping Agent** یک دستیار خرید هوشمند است که:

- 🧠 **نیاز کاربر را درک می‌کند** — حتی با زبان طبیعی و درخواست‌های مبهم
- 🤔 **تصمیم می‌گیرد** — کدام Tool را با چه پارامتری صدا بزند
- 🔧 **Tool Calling واقعی** — نه Mock، همه به API واقعی فروشگاه وصل
- 💬 **Context چندمرحله‌ای** — «دومی رو اضافه کن» را می‌فهمد
- 🔍 **جستجوی معنایی** — با Qdrant + embedding (حتی با کلمات متفاوت)
- 📊 **مقایسه هوشمند** — جدول مقایسه ساختاریافته
- 🛡️ **مدیریت خطا** — محصول ناموجود، درخواست مبهم، ...

---

## 🏪 فروشگاه پایه

این پروژه روی یک فروشگاه اینترنتی متن‌باز ساخته شده:

**🔗 [ecommerce-platform](https://github.com/body-emad1223/ecommerce-platform)**

| ویژگی | توضیح |
|---|---|
| **Stack** | Next.js + Express + Prisma + PostgreSQL + Redis |
| **API** | REST (`/api/v1/...`) + GraphQL (`/api/v1/graphql`) |
| **Swagger** | `http://localhost:5000/api-docs` |
| **Docker** | `docker compose up` |
| **Seed** | ۱۰ محصول، ۱۷ variant، ۳ کاربر |

### راه‌اندازی فروشگاه

```bash
git clone https://github.com/body-emad1223/ecommerce-platform.git
cd ecommerce-platform/src

# فایل‌های env
cp .env.example .env
cp server/.env.example server/.env
cp client/.env.example client/.env.local

# ویرایش env (طبق README فروشگاه)
# src/.env: POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB
# src/server/.env: DATABASE_URL, REDIS_URL, JWT_SECRET
# src/client/.env.local: NEXT_PUBLIC_API_URL_DEV, ...

# اجرا
docker compose up --build


┌─────────────────────────────────────────┐
│  کاربر (مرورگر / UI)                     │
└──────────────┬──────────────────────────┘
               │ HTTP
               ▼
┌─────────────────────────────────────────┐
│  Agent (Python + LangChain)              │
│  ┌─────────────────────────────────┐    │
│  │  LLM (Muse Ember / AvalAI)       │    │
│  │  - درک نیاز                      │    │
│  │  - تصمیم‌گیری                     │    │
│  │  - Tool Calling                  │    │
│  └──────────────┬──────────────────┘    │
│                 │                        │
│  ┌──────────────▼──────────────────┐    │
│  │  Tools Layer (۱۲ Tool)           │    │
│  │  - search_products               │    │
│  │  - semantic_search (Qdrant)      │    │
│  │  - get_product_details           │    │
│  │  - add_to_cart                   │    │
│  │  - ...                           │    │
│  └──────────────┬──────────────────┘    │
│                 │                        │
│  ┌──────────────▼──────────────────┐    │
│  │  Context Manager                 │    │
│  │  - history                       │    │
│  │  - last_products                 │    │
│  │  - session                       │    │
│  └─────────────────────────────────┘    │
└──────────────┬──────────────────────────┘
               │ httpx
               ▼
┌─────────────────────────────────────────┐
│  فروشگاه (localhost:5000)                │
│  - REST API (/api/v1/...)                │
│  - GraphQL (/api/v1/graphql)             │
│  - PostgreSQL + Redis                    │
└─────────────────────────────────────────┘



مستندات فروشگاه
https://github.com/body-emad1223/ecommerce-platform


# در ترمینال دوم:
docker compose exec server npx prisma migrate deploy
docker compose exec server npm run seed
