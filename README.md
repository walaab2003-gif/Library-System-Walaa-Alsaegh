# Library System -Walaa Alsaegh

# 📚 Library Management System

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

A multi-page web application built by **Walaa Alsaegh** using **Python**, **Streamlit**, and **Pandas** to digitize library operations, manage book inventory, automate 14-day loan tracking, and visualize collection analytics in real time[cite: 4, 7].

---

## 🔗 Live Demo & Walkthrough

- **🚀 Live Streamlit App:** [Open Application](https://library-system-walaa-alsaegh-6rk9gxou78lmmcnwwsdp7z.streamlit.app/)[cite: 7]
- **🎥 Video Walkthrough:** [Watch Demo Video](https://drive.google.com/file/d/1DiJ4UD4V9F2fZZRnLSP9ZKg4bcpjiBLl/view?usp=sharing)[cite: 7]

---

## ✨ Key Features

- **➕ Add Book (`st.form`):** Clean form interface with input validation requiring `Title` and `Author`, predefined genre selection (`Magic`, `Romance`, `Adventure`, `History`, `Science`, `Mystery`, or `Other` with custom genre support), `ISBN`, and initial `Status` (`Available` / `Checked Out`).
- **🔄 Check-In / Check-Out Workflow:**
  - **14-Day Check-Out:** Automatically updates book status to `Checked Out`, records the `Borrower`, and calculates a `Due Date` 14 days from the loan date.
  - **Smart Check-In:** Resets borrower fields upon return and triggers a late-return warning if the book was returned past its due date.
- **🔍 Search & Inventory Management:** Filter books dynamically by status (`All`, `Available`, `Checked Out`) and perform case-insensitive keyword searches across `Title`, `Author`, and `Genre` (minimum 2 characters).
- **📊 Summary Dashboard & Analytics:**
  - Top-level KPI cards tracking **Total Books**, **Available**, **Checked Out**, and **Overdue** items.
  - Side-by-side interactive bar charts displaying **Books by Genre** and **Books by Status**.
- **⚠️ Global Overdue Alerts & CSV Export:** Persistent alert banner across all pages whenever loans pass their due date, plus a one-click **Download CSV** button in the sidebar.

---

## 📸 Application Screenshots



| Add Book & Validation | Check-In / Check-Out |
| :---: | :---: |
| ![Add Book Page](assets/add_book.png) | ![Check-In Check-Out Page](assets/checkin_checkout.png) |

| Search & Inventory | Summary Dashboard |
| :---: | :---: |
| ![Search & Inventory Page](assets/search_inventory.png) | ![Summary Dashboard](assets/summary_dashboard.png) |



