import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


conn= sqlite3.connect("foodwaste.db", check_same_thread= False, timeout= 10)
c= conn.cursor()
providers= pd.read_csv('Providers_data_.csv')
receivers= pd.read_csv('receivers_data.csv')
food_listings= pd.read_csv('food_listings_data.csv')
claims_data= pd.read_csv('claims_data.csv')

#st.image("C:\Users\asus\Downloads\Food Waste Bin Pizza.webp")

#   c.execute("""
#       Create table if not exists providers(
#       Provider_ID Integer primary key,
#       Name text,
#       Type text,
#   	 Address text,
#   	 City text,
#   	 Contact text
#   
#   )
#   """)
#   conn.commit()
#   
#   for i, row in providers.iterrows():
#       c.execute("""
#           Insert into providers(Provider_ID, Name, Type, Address, City, Contact)
#           values(?, ?, ?, ?, ?, ?)
#       """, tuple(row))
#   
#   c.execute("""
#       Create table if not exists receivers(
#       Receiver_ID Integer primary key,
#       Name text,
#       Type text,
#   	City text,
#   	Contact text
#   
#   )
#   """)
#   conn.commit()
#   for i, row in receivers.iterrows():
#       c.execute("""
#           Insert into receivers(Receiver_ID, Name, Type, City, Contact)
#           values(?, ?, ?, ?, ?)
#       """, tuple(row))
#   
#   c.execute("""
#       Create table if not exists food_listings(
#       Food_ID Integer primary key,
#       Food_Name text,
#       Quantity integer,
#       Expiry_Date text,
#       Provider_ID integer,
#       Provider_Type text,
#       Location varchar(100),
#       Food_Type text,
#       Meal_Type text
#   )
#   """)
#   conn.commit()
#     
#   food_listings['Expiry_Date']= food_listings['Expiry_Date'].astype(str)
#   for i, row in food_listings.iterrows():
#       c.execute("""
#           Insert into food_listings(Food_ID, Food_Name, Quantity, Expiry_Date, Provider_ID, Provider_Type, Location, Food_Type, Meal_Type)
#           values(?, ?, ?, ?, ?, ?, ?, ?, ?)
#       """, tuple(row))
#   
#   c.execute("""
#       Create table if not exists claims_data(
#       Claim_ID integer primary key,
#   	Food_ID	integer,
#       Receiver_ID integer,
#   	Status text,
#   	Timestamp text
#   
#   )
#   """)
#   conn.commit()
#   claims_data['Timestamp']= claims_data['Timestamp'].astype(str)
#   for i, row in claims_data.iterrows():
#       c.execute("""
#           Insert into claims_data(Claim_ID, Food_ID, Receiver_ID, Status, Timestamp)
#           values(?, ?, ?, ?, ?)
#       """, tuple(row))
#       
#        
#     
#   
st.set_page_config(page_title="Food Waste Management System", layout= "wide")
st.title("Food Waste Management System")
st.image("C:/Users/asus/Downloads/b52333ca-6f25-4cb2-9883-8b81d7d600c3.jpg")
menu = ["Project Introduction", "View Tables", "CRUD Operations", "SQL Queries & Visualizations"]
choice = st.sidebar.selectbox("Select a section", menu)

if choice=="Project Introduction" :
    st.header("Project Introduction")
    st.write("""
     This Food Waste Management System helps reduce food wastage by:
        - Tracking food donations from providers
        - Allowing CRUD operations on the donation database
        - Visualizing donation trends
        - Running custom SQL queries
    """)
elif choice == "View Tables":
    x = st.selectbox('Tables',['Food Donation','Food Receivers','Food listings data'],index=None)

    if x=="Food Donation":
        df= pd.read_sql("select * from providers", conn)
        conn.close()
        st.dataframe(df)
    if x=="Food Receivers":
        df= pd.read_sql("select * from receivers", conn)
        conn.close()
        st.dataframe(df)
    if x==("Food listings data"):
        df= pd.read_sql("select * from food_listings", conn)
        conn.close()
        st.dataframe(df)


elif choice == "CRUD Operations":
    st.header("Manage Food Donations")
    crud_menu= ["Add", "Update", "Delete"]
    crud_choice= st.radio("select operation", crud_menu)

    if crud_choice == "Add":
      st.subheader("Add New Donation")
      ID =st.text_input("ID")
      provider= st.text_input("Provider Name")
      type= st.text_input("Food Type")
      address= st.text_input("Address")
      city= st.text_input("city")
      contact_number = st.text_input("contact number")
      if contact_number:
            if not (contact_number.isdigit() and len(contact_number) == 10):
                st.error("Please enter a valid 10-digit number")

      if st.button("Add Donation"):
         c.execute("Insert into providers(Provider_ID ,Name, Type, Address, City, Contact) values (?,?,?,?,?,?)",
         (ID, provider, type, address, city, contact_number))
         conn.commit()
         st.success("Donation added successfully !")

    elif crud_choice =="Update":
        st.subheader("Update Donation Record")
        df = pd.read_sql("select * from providers", conn)
        ids= df['Provider_ID'].tolist()
        record_id= st.selectbox("Select Record ID to Update", ids)
        n_id= st.text_input("ID")
        n_provider= st.text_input("Name")
        n_type= st.text_input("Type")
        n_Address= st.text_input("Address")
        n_city= st.text_input("city")
        n_contact= st.text_input("Contact")

        if st.button("Update"):
            c.execute("Update providers SET Provider_ID=?, Name =?, Type=?, Address=?, City=?, Contact=? Where Provider_ID=?",(n_id, n_provider,n_type, n_Address, n_city, n_contact, record_id))
            conn.commit()
            st.success("Record Updated !")

    elif crud_choice== "Delete":
        st.subheader("Delete Donation Record")
        df= pd.read_sql("select * from providers", conn)
        ids= df["Provider_ID"].tolist()
        record_id= st.selectbox("select Record ID to Delete", ids)
        if st.button("Delete"):
            c.execute("Delete from providers where Provider_ID=?", (record_id))
            conn.commit()
            st.warning("Record Deleted !")

elif choice== "SQL Queries & Visualizations":
    st.header("Data Visualizations of Different SQL Queries")
    if st.button("Show Visualizations"):
        st.subheader("Visualization 1")       
        df1= pd.read_sql("""select City, count(*) as Provider_count 
                           from providers
                           Group by City
                           order by Provider_count desc
                           limit 10""", conn)
        fig, ax = plt.subplots()
        ax.bar(df1['City'], df1['Provider_count'])
        ax.set_xlabel('City')
        plt.xticks(rotation= 90)
        ax.set_ylabel('Provider count')
        st.pyplot(fig)# ax.title("Providers Count in different cities")

        st.subheader("visualization 2") 
        df2= pd.read_sql("""select p.City, count(Receiver_ID) as Receiver_count, count(Provider_ID) as Provider_count
              from receivers as r
              join providers as p
              on r.City = p.City
              Group by r.City """,conn)
        fig,ax = plt.subplots()
        ax.bar(df2['City'], df2["Provider_count"])
        ax.set_xlabel('City')
        ax.set_ylabel('Provider count')
        plt.xticks(rotation= 90)
        st.pyplot(fig)

        st.subheader("visualization 3")
        df3= pd.read_sql("""
               select City, Contact
               from providers
               Where City in (select distinct City from providers)""",conn)
        fig= px.treemap(df3, path= ["City","Contact"], color= "City", color_continuous_scale= "Viridis")
        st.subheader("Treemap chart showing different city and contacts")
        st.plotly_chart(fig,use_container_width = True)      

        st.subheader("Visualization 4")
        df4= pd.read_sql("""select p.City as City, count(Food_Name) as food_listings_count
            from food_listings f
            inner join providers p 
            on f.Provider_ID = p.Provider_ID
            group by p.City
            order by food_listings_count DESC
            limit 5""",conn)
        fig,ax = plt.subplots()
        ax.barh(df4['City'], df4['food_listings_count'], color= "skyblue")
        ax.set_title("Food listings by different cities")
        ax.set_xlabel("Number of food listings")
        ax.set_ylabel("City")
        st.pyplot(fig)

        df5= pd.read_sql("""
            select Food_Type, count(Food_Type) Count
            from food_listings
            Group by Food_Type
            Order by COUNT DESC""",conn)
        fig,ax= plt.subplots()
        bars= ax.bar(df5['Food_Type'], df5['Count'],color = 'coral')
        ax.set_title("Count of food listings by Food Type")
        ax.set_xlabel("Food Type")
        ax.set_ylabel("Count")
        plt.xticks(rotation= 90)
        ax.bar_label(bars, labels= [str(v) for v in df5['Count']])
        st.pyplot(fig)

        df6= pd.read_sql(""" select f.Provider_ID, p.Name as Provider_Name, sum(f.Quantity)Total_Quantity_of_Food_donated
         from food_listings f 
         join providers p 
         on f.Provider_ID= P.Provider_ID
         Group by f.Provider_ID, Provider_Name
         Order by Total_Quantity_of_Food_donated DESC; """,conn)
        fig=  px.bar(df6, x= 'Provider_Name', y='Total_Quantity_of_Food_donated')
        fig.update_traces(textposition='outside')
        fig.update_layout(xaxis_title='Provider_Name', yaxis_title='Total Quantity of food donated')
        st.plotly_chart(fig,use_container_width=True)






