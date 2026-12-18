class TestProductSalesAnalysisIII:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Sales;

            Create table If Not Exists Sales (sale_id int, product_id int, year int, quantity int, price int);
            Truncate table Sales;
            insert into Sales (sale_id, product_id, year, quantity, price) values ('1', '100', '2008', '10', '5000');
            insert into Sales (sale_id, product_id, year, quantity, price) values ('2', '100', '2009', '12', '5000');
            insert into Sales (sale_id, product_id, year, quantity, price) values ('7', '200', '2011', '15', '9000');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Sales")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT s2.product_id, s2.first_year, s1.quantity, s1.price
            FROM Sales s1
            INNER JOIN (
                SELECT 
                    s.product_id,
                    MIN(year) as first_year
                FROM Sales s
                GROUP BY s.product_id
            ) s2
            ON s2.product_id = s1.product_id
            AND s2.first_year = s1.year
            ORDER BY s2.product_id ASC;
        """

        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
