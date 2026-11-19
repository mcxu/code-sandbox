class TestImmediateFoodDeliveryII:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Delivery;

            Create table If Not Exists Delivery (delivery_id int, customer_id int, order_date date, customer_pref_delivery_date date);
            Truncate table Delivery;
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('1', '1', '2019-08-01', '2019-08-02');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('2', '2', '2019-08-02', '2019-08-02');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('3', '1', '2019-08-11', '2019-08-12');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('4', '3', '2019-08-24', '2019-08-24');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('5', '3', '2019-08-21', '2019-08-22');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('6', '2', '2019-08-11', '2019-08-13');
            insert into Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date) values ('7', '4', '2019-08-09', '2019-08-09');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Delivery")
        print("\n", data_df)
        """
            delivery_id  customer_id  order_date customer_pref_delivery_date
        0            1            1  2019-08-01                  2019-08-02
        1            2            2  2019-08-02                  2019-08-02
        2            3            1  2019-08-11                  2019-08-12
        3            4            3  2019-08-24                  2019-08-24
        4            5            3  2019-08-21                  2019-08-22
        5            6            2  2019-08-11                  2019-08-13
        6            7            4  2019-08-09                  2019-08-09
        """
    
    def test_query(self, pg_client):
        query = """
            SELECT 
                ROUND(
                    COUNT(d.order_date) FILTER (WHERE d.order_date = d.customer_pref_delivery_date)::numeric* 100 / COUNT(d.order_date),
                    2
                ) AS immediate_percentage
            FROM Delivery d
            INNER JOIN (
                SELECT customer_id, MIN(order_date) AS first_order
                FROM Delivery
                GROUP BY customer_id
            ) f
            ON d.customer_id = f.customer_id
            AND d.order_date = f.first_order;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
