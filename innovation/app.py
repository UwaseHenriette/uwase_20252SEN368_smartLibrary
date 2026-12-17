import streamlit as st
import oracledb
import pandas as pd

st.set_page_config(
    page_title="Smart Library Dashboard",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Smart Library Circulation and Reservation System")
st.caption("Live analytics powered by Oracle Database 21c")

st.sidebar.header("Database Connection")
password = st.sidebar.text_input(
    "SMART_LIBRARY password",
    type="password"
)

if password:
    try:
        conn = oracledb.connect(
            user="SMART_LIBRARY",
            password=password,
            host="localhost",
            port=1521,
            service_name="ORCLPDB"
        )

        cursor = conn.cursor()

        # Main dashboard metrics
        cursor.execute("SELECT COUNT(*) FROM BORROWER_INSTITUTION")
        borrowers = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM ILL_TRANSACTION")
        transactions = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM PUBLICATION")
        publications = cursor.fetchone()[0]

        col1, col2, col3 = st.columns(3)
        col1.metric("Borrower Institutions", f"{borrowers:,}")
        col2.metric("ILL Transactions", f"{transactions:,}")
        col3.metric("Publications", f"{publications:,}")

        st.divider()

        # Interactive borrower search
        st.subheader("🔎 Search and Filter Borrowers")

        cursor.execute("""
            SELECT DISTINCT BORROWER_COUNTRY
            FROM BORROWER_INSTITUTION
            WHERE BORROWER_COUNTRY IS NOT NULL
            ORDER BY BORROWER_COUNTRY
        """)

        countries = [row[0] for row in cursor.fetchall()]

        country = st.selectbox(
            "Select country",
            ["All countries"] + countries
        )

        search_code = st.text_input("Search borrower code")

        sql = """
            SELECT BORROWER_CODE,
                   BORROWER_COUNTRY,
                   ILL_CIRCULATION_2009_2013
            FROM BORROWER_INSTITUTION
            WHERE 1=1
        """

        params = {}

        if country != "All countries":
            sql += " AND BORROWER_COUNTRY = :country"
            params["country"] = country

        if search_code:
            sql += " AND BORROWER_CODE LIKE :code"
            params["code"] = "%" + search_code + "%"

        sql += " ORDER BY BORROWER_CODE"

        cursor.execute(sql, params)
        rows = cursor.fetchall()
        columns = [item[0] for item in cursor.description]

        borrower_data = pd.DataFrame(rows, columns=columns)

        st.write(f"Matching records: {len(borrower_data):,}")
        st.dataframe(borrower_data, use_container_width=True)

        # Transactions by year
        st.divider()
        st.subheader("📊 Transactions by Year")

        cursor.execute("""
            SELECT ILL_YEAR, COUNT(*) AS TOTAL_TRANSACTIONS
            FROM ILL_TRANSACTION
            GROUP BY ILL_YEAR
            ORDER BY ILL_YEAR
        """)

        yearly = pd.DataFrame(
            cursor.fetchall(),
            columns=["ILL_YEAR", "TOTAL_TRANSACTIONS"]
        )

        st.bar_chart(yearly.set_index("ILL_YEAR"))

        # Circulation by country
        st.divider()
        st.subheader("🌍 Circulation by Country")

        cursor.execute("""
            SELECT BORROWER_COUNTRY,
                   SUM(NVL(ILL_CIRCULATION_2009_2013, 0))
                   AS TOTAL_CIRCULATION
            FROM BORROWER_INSTITUTION
            WHERE BORROWER_COUNTRY IS NOT NULL
            GROUP BY BORROWER_COUNTRY
            ORDER BY TOTAL_CIRCULATION DESC
            FETCH FIRST 10 ROWS ONLY
        """)

        circulation = pd.DataFrame(
            cursor.fetchall(),
            columns=["COUNTRY", "TOTAL_CIRCULATION"]
        )

        st.bar_chart(
            circulation.set_index("COUNTRY")
        )

        st.subheader("Top 10 Countries by Circulation")
        st.dataframe(circulation, use_container_width=True)

        cursor.close()
        conn.close()

        st.success("Connected successfully to Oracle Database 21c.")

    except Exception as e:
        st.error(f"Database connection error: {e}")

else:
    st.info("Enter your SMART_LIBRARY password in the sidebar.")