import os  # check if CSV file exists
from datetime import date, timedelta  # handle dates and due dates
import pandas as pd  # data tables and CSV
import streamlit as st  # web app UI

# basic page setup
st.set_page_config(page_title="Library System", page_icon="📚", layout="wide")

# expected columns for the library table
COLUMNS = ["Title", "Author", "Genre", "ISBN", "Status", "Borrower", "Due Date"]
# dropdown options for book genres
DEFAULT_GENRES = [
    "Magic",
    "Romance",
    "Adventure",
    "History",
    "Science",
    "Mystery",
    "Other",
]


def save_df(df: pd.DataFrame) -> None:
    # keep in session and save to CSV
    st.session_state.library_df = df
    df.to_csv("Library.csv", index=False)


# load data once per session
if "library_df" not in st.session_state:
    if os.path.exists("Library.csv"):
        df_init = pd.read_csv("Library.csv").fillna("")
        # add missing columns if an older CSV is used
        for col in COLUMNS:
            if col not in df_init.columns:
                df_init[col] = ""
        # fix old status spelling
        df_init["Status"] = df_init["Status"].replace("Checked-out", "Checked Out")
        st.session_state.library_df = df_init[COLUMNS]
    else:
        st.session_state.library_df = pd.DataFrame(columns=COLUMNS)

df = st.session_state.library_df.copy()
today_str = str(date.today())

# find overdue checked-out books
overdue_df = df[
    (df["Status"] == "Checked Out")
    & (df["Due Date"].astype(str).str.strip() != "")
    & (df["Due Date"].astype(str) < today_str)
]

# sidebar menu and CSV export
with st.sidebar:
    st.title("📚 Library Menu")
    page = st.radio(
        "Navigate",
        ["Add Book", "Check-In / Check-Out", "Search & Inventory", "Summary Page"],
    )

    st.divider()
    st.caption("Export Data")
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name="Library.csv",
        mime="text/csv",
        use_container_width=True,
    )

# show warning banner if any book is overdue
if len(overdue_df) > 0:
    st.error(f"Alert: {len(overdue_df)} overdue book(s)!", icon="⚠️")
########################################################################

# 1) Add Book Page
if page == "Add Book":
    st.title("Add Book", anchor=False)

    with st.container(border=True):
        # form clears inputs after submit
        with st.form("add_book_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                title = st.text_input("Title *")
            with c2:
                author = st.text_input("Author *")
            with c3:
                genre_choice = st.selectbox("Genre", DEFAULT_GENRES)

            # optional text box if user picks Other
            custom_genre = st.text_input(
                "Custom Genre (if you selected 'Other')",
                placeholder="e.g., Statistics",
            )

            c4, c5 = st.columns(2)
            with c4:
                isbn = st.text_input("ISBN")
            with c5:
                status = st.selectbox("Status", ["Available", "Checked Out"])

            submitted = st.form_submit_button("Save Book", type="primary")

        if submitted:
            clean_title = title.strip()
            clean_author = author.strip()
            # use custom genre when Other is chosen and filled
            final_genre = (
                custom_genre.strip()
                if genre_choice == "Other" and custom_genre.strip()
                else genre_choice
            )

            # require title and author
            if not clean_title or not clean_author:
                st.warning("Please enter both Title and Author before saving.")
            else:
                new_row = pd.DataFrame(
                    [
                        {
                            "Title": clean_title,
                            "Author": clean_author,
                            "Genre": final_genre,
                            "ISBN": isbn.strip(),
                            "Status": status,
                            "Borrower": "",
                            "Due Date": "",
                        }
                    ]
                )
                updated_df = pd.concat([df, new_row], ignore_index=True)
                save_df(updated_df)
                st.success(f"Saved '{clean_title}'.")
                st.rerun()
###################################################################

# 2) Check-In / Check-Out Page
elif page == "Check-In / Check-Out":
    st.title("Check-In / Check-Out", anchor=False)

    if df.empty:
        st.info("No books in the library yet. Add a book first.")
    else:
        with st.container(border=True):
            c1, c2 = st.columns(2)
            with c1:
                selected_title = st.selectbox("Select Book", df["Title"].tolist())
            with c2:
                borrower = st.text_input("Borrower Name")

            b1, b2 = st.columns(2)
            with b1:
                # set 14-day loan period
                if st.button("Check-Out (14 Days)", type="primary", use_container_width=True):
                    if not borrower.strip():
                        st.warning("Please enter the borrower's name.")
                    else:
                        due_date = str(date.today() + timedelta(days=14))
                        mask = df["Title"] == selected_title
                        df.loc[mask, "Status"] = "Checked Out"
                        df.loc[mask, "Borrower"] = borrower.strip()
                        df.loc[mask, "Due Date"] = due_date
                        save_df(df)
                        st.success(f"Checked out '{selected_title}'. Due date: {due_date}")
                        st.rerun()

            with b2:
                # return book and clear borrower info
                if st.button("Check-In", use_container_width=True):
                    mask = df["Title"] == selected_title
                    due_vals = df.loc[mask, "Due Date"].tolist()
                    old_due = str(due_vals[0]) if due_vals else ""

                    df.loc[mask, "Status"] = "Available"
                    df.loc[mask, "Borrower"] = ""
                    df.loc[mask, "Due Date"] = ""
                    save_df(df)

                    # warn if it was returned past due date
                    if old_due and old_due != "nan" and today_str > old_due:
                        st.warning(f"Book returned late! Due date was: {old_due}")
                    else:
                        st.success(f"Checked in '{selected_title}'.")
                    st.rerun()
###################################################################

# 3) Search & Inventory Page
elif page == "Search & Inventory":
    st.title("Search & Inventory", anchor=False)

    with st.container(border=True):
        c1, c2 = st.columns([2, 1])
        with c1:
            search = st.text_input(
                "Search Book (min 2 characters)",
                placeholder="Search by title, author, or genre...",
            )
        with c2:
            status_filter = st.selectbox("Inventory Filter", ["All", "Available", "Checked Out"])

        filtered_df = df.copy()
        if status_filter != "All":
            filtered_df = filtered_df[filtered_df["Status"] == status_filter]

        clean_search = search.strip()
        # wait for at least 2 chars so search isn't too noisy
        if len(clean_search) == 1:
            st.info("Type at least 2 characters to filter search results.")
        elif len(clean_search) >= 2:
            mask = (
                filtered_df["Title"].astype(str).str.contains(clean_search, case=False, na=False)
                | filtered_df["Author"].astype(str).str.contains(clean_search, case=False, na=False)
                | filtered_df["Genre"].astype(str).str.contains(clean_search, case=False, na=False)
            )
            filtered_df = filtered_df[mask]

        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
#################################################################

# 4) Summary Page
elif page == "Summary Page":
    st.title("Library Summary", anchor=False)

    total_books = len(df)
    available_books = len(df[df["Status"] == "Available"])
    checked_out_books = len(df[df["Status"] == "Checked Out"])

    # top KPI cards
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Books", total_books)
    m2.metric("Available", available_books)
    m3.metric("Checked Out", checked_out_books)
    m4.metric("Overdue", len(overdue_df))

    if total_books == 0:
        st.info("No books yet.")
    else:
        # side-by-side charts
        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            with st.container(border=True):
                st.subheader("Books by Genre", anchor=False)
                genre_data = df["Genre"].replace("", "Unspecified").value_counts().reset_index()
                genre_data.columns = ["Genre", "Counts"]
                st.bar_chart(genre_data, x="Genre", y="Counts", color="Genre")

        with chart_col2:
            with st.container(border=True):
                st.subheader("Books by Status", anchor=False)
                status_data = df["Status"].replace("", "Unspecified").value_counts().reset_index()
                status_data.columns = ["Status", "Counts"]
                st.bar_chart(status_data, x="Status", y="Counts", color="#4682B4")
            
