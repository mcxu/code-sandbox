class TestBiggestSingleNumber:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS MyNumbers;

            Create table If Not Exists MyNumbers (num int);
            Truncate table MyNumbers;
            insert into MyNumbers (num) values ('8');
            insert into MyNumbers (num) values ('8');
            insert into MyNumbers (num) values ('3');
            insert into MyNumbers (num) values ('3');
            insert into MyNumbers (num) values ('1');
            insert into MyNumbers (num) values ('4');
            insert into MyNumbers (num) values ('5');
            insert into MyNumbers (num) values ('6');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM MyNumbers")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT MAX(cte.num) as num
            FROM (
                SELECT mn.num
                FROM MyNumbers mn
                GROUP BY mn.num
                HAVING COUNT(mn.num) = 1
            ) cte;
        """

        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
