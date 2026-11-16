# https://leetcode.com/problems/monthly-transactions-i/description/?envType=study-plan-v2&envId=top-sql-50

class TestMonthlyTransactions:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Transactions;

            CREATE TYPE apdec AS ENUM ('approved', 'declined');
            Create table If Not Exists Transactions (id int, country varchar(4), state apdec, amount int, trans_date date);
            Truncate table Transactions;
            insert into Transactions (id, country, state, amount, trans_date) values ('121', 'US', 'approved', '1000', '2018-12-18');
            insert into Transactions (id, country, state, amount, trans_date) values ('122', 'US', 'declined', '2000', '2018-12-19');
            insert into Transactions (id, country, state, amount, trans_date) values ('123', 'US', 'approved', '2000', '2019-01-01');
            insert into Transactions (id, country, state, amount, trans_date) values ('124', 'DE', 'approved', '2000', '2019-01-07');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Transactions")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT 
                TO_CHAR(t.trans_date, 'YYYY-MM') AS month,
                t.country,
                COUNT(t.trans_date) AS trans_count,
                COALESCE(
                    COUNT(t.trans_date) FILTER (WHERE t.state = 'approved'),
                    0
                ) AS approved_count,
                SUM(t.amount) AS trans_total_amount,
                COALESCE(
                    SUM(t.amount) FILTER (WHERE t.state = 'approved'),
                    0
                ) AS approved_total_amount
            FROM Transactions t
            GROUP BY month, t.country;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
