import os
import streamlit as st
import pandas as pd
from datetime import date,timedelta

columns=["Title","Author","Genre","ISBN","Status","Borrower","Due Date"]

if "library_df" not in st.session_state:
    if os.path.exists("Library.csv"):
        st.session_state.library_df=pd.read_csv("Library.csv").fillna("")
    else:
        st.session_state.library_df=pd.DataFrame(columns=columns)
               
with st.sidebar:
    page_chosen = st.radio(
        "SIDE BAR",
        ("Manage Book Page", "Summary Page")
       
    )
     # for download csv file button
    st.write("Download CSV File")

    df= st.session_state.library_df
    csv_data=df.to_csv(index=False).encode("utf-8")
    st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="Library.csv",
    mime="text/csv",
    
)
   
    # title for Manage Book Page

if page_chosen == "Manage Book Page":
    st.title("Library System ", anchor=False)
    
   
    df= st.session_state.library_df
    today= str(date.today())
    
    # red alert for overdue books
    overdue = df [
        (df["Status"] == "Checked Out")
        & (df["Due Date"].astype(str) !="")
        & (df["Due Date"].astype(str) < today)]
    
    if len(overdue)>0:
        st.error(f" Alert: {len(overdue)} overdue book(s) !",icon="⚠️")
    
    # subheader for Add book
    with st.container(border=True):
        st.subheader("Add Book", anchor=False)
        col1,col2,col3=st.columns(3)
        with col1:
            Title=st.text_input("Title")
        with col2:
            Author=st.text_input("Author")
        with col3:
            Genre=st.text_input("Genre")
        
        col4,col5=st.columns(2)
        with col4:
            ISBN=st.text_input("ISBN")
        with col5:
            Status=st.selectbox("Status",["Available","Checked Out"])
    
        if st.button ("Save Book "):
            new_row =pd.DataFrame([{ "Title":Title,
                                "Author":Author, 
                                "Genre":Genre, 
                                "ISBN":ISBN, 
                                "Status":Status,
                                "Borrower":"",
                                "Due Date":""
                               }])
            st.session_state.library_df = pd.concat([st.session_state.library_df, new_row], ignore_index=True)
            st.session_state.library_df.to_csv("Library.csv" , index =False)
            st.write("Book Saved")
        
     #  subheader for check-in & check-out
       
    with st.container(border=True):
        st.subheader("Check-In / Check-Out", anchor=False)
        
            
        df=st.session_state.library_df
        col1,col2=st.columns(2)
        with col1:
            book=st.selectbox("Select Book", df["Title"])
        with col2:    
            borrower = st.text_input("Borrower Name")
    
        if st.button("Check-Out"):
            
            
            due_date = str(date.today()+ timedelta(days=14)) # due date is 14 days from today 
                                                             # ( change + to - to check the alarnt and num of 14)
            
            df.loc[df["Title"] == book,"Status"]="Checked Out" # mark this book as check out
            df.loc[df["Title"] == book,"Borrower"]=borrower  # save who took the book
            df.loc[df["Title"] == book,"Due Date"]=due_date  # save the return date
            st.session_state.library_df =df
            st.session_state.library_df.to_csv("Library.csv" , index =False)
            st.write("Checked Out! , Due:" ,due_date)
            
            
        
        if st.button("Check-In"): 
            
            old_due= str (df.loc[df["Title"] == book,"Due Date"].values[0])
            today= str(date.today())
            
            df.loc[df["Title"] == book,"Status"]="Available" # mark this book available again
            df.loc[df["Title"] == book,"Borrower"]= ""  # clear borrower name
            df.loc[df["Title"] == book,"Due Date"]= ""  # clear due date
            st.session_state.library_df =df
            st.session_state.library_df.to_csv("Library.csv" , index =False)
            # wwrning when check in after due date
            if old_due != "" and old_due != "nan" and today > old_due:
                st.warning("Book Returend late ! Due Date was :" + old_due)
            st.write("Checked in!")
           
        
         
            
    with st.container(border=True):  
        st.subheader("Search and Inventory", anchor=False)  
        df=st.session_state.library_df
        
   
        search = st.text_input("Search Book")
    
        if search !="" : # if the user typed something
            look= (
                df["Title"].str.contains(search, case=False , na= False) # finding matching title , casa= false (ignore uppercase and  lowercase) , na= false( not crash if colum title is empty)
                |df["Author"].str.contains(search, case=False , na= False) #finding matching title
                |df["Genre"].str.contains(search, case=False , na= False)) #finding matching title
            
            found= df[look]
            st.dataframe(found) # show matching book
    
   
        filtered = st.selectbox("Inventory" , ["All" , "Available","Checked Out"])
    
        if filtered =="All":
            st.dataframe(df) # show every books
            
        if filtered =="Checked Out":
            st.dataframe(df[df["Status"] == "Checked Out"])# show only checked out books
             
        if filtered =="Available":      
            st.dataframe(df[df["Status"] == "Available"])# show only available books
    
    ############################################################################################################################
    
    
    #title for summary Page
elif page_chosen == "Summary Page":
    st.title(" library Summary", anchor=False)   
    
    
    df= st.session_state.library_df
    today= str(date.today())
    
    # counting books 
    
    total_books=len(df)
    available_books=len(df[df["Status"] =="Available"])
    checked_out_books= len(df[df["Status"] =="Checked Out"])
    overdue_books = df [
        (df["Status"] == "Checked Out")
        & (df["Due Date"].astype(str) !="")
        & (df["Due Date"].astype(str) < today)]
    
    
    # shows number of total books , available books, checked out and overdue
    
    col1,col2,col3,col4 = st.columns(4)
    
    with col1:
        with st.container(border=True):  
            st.metric("Total Books", total_books)
        
    with col2:
        with st.container(border=True):  
            st.metric("Available", available_books)
        
    with col3: 
        with st.container(border=True):  
            st.metric("Checked Out", checked_out_books)
        
    with col4:
        with st.container(border=True):  
            st.metric("Overdue", len(overdue_books))
            
    
    
    # charts 
    # Bar chart for Books by Genre
    if total_books>0:
        with st.container(border=True):
            st.subheader("Books by Genre", anchor=False)
            genre_data= df["Genre"].value_counts().reset_index()
            genre_data.columns=["Genre","Counts"]
            st.bar_chart(genre_data ,x="Genre",y="Counts", x_label= "Genre" , y_label="Counts" , color = "Genre")
            
    # Bar chart for Books by status    
        with st.container(border=True):
            st.subheader("Books by Status", anchor=False)
            df["Status"]= df["Status"].replace("Checked-out","Checked Out")
            st.bar_chart(df["Status"].value_counts(), x_label="Status", y_label="Counts" , color='#4682B4')
            
    else :
        st.write("No Books Yet.")
            