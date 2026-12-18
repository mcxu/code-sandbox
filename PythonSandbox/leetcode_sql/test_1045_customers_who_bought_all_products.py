class TestCustomersWhoBoughtAllProducts:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Customer, Product;

            Create table If Not Exists Customer (customer_id int, product_key int);
            Create table Product (product_key int);
            Truncate table Customer;
            insert into Customer (customer_id, product_key) values ('1', '5');
            insert into Customer (customer_id, product_key) values ('2', '6');
            insert into Customer (customer_id, product_key) values ('3', '5');
            insert into Customer (customer_id, product_key) values ('3', '6');
            insert into Customer (customer_id, product_key) values ('1', '6');
            Truncate table Product;
            insert into Product (product_key) values ('5');
            insert into Product (product_key) values ('6');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Customer")
        print("\n", data_df)

        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Product")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT customer_id
            FROM Product p
            LEFT JOIN Customer c
            ON p.product_key = c.product_key;
        """

        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
