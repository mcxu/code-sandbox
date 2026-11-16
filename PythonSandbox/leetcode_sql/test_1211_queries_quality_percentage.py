# https://leetcode.com/problems/queries-quality-and-percentage/description/?envType=study-plan-v2&envId=top-sql-50

class TestQueriesQualityAndPercentage:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Queries;

            Create table If Not Exists Queries (query_name varchar(30), result varchar(50), position int, rating int);
            Truncate table Queries;
            insert into Queries (query_name, result, position, rating) values ('Dog', 'Golden Retriever', '1', '5');
            insert into Queries (query_name, result, position, rating) values ('Dog', 'German Shepherd', '2', '5');
            insert into Queries (query_name, result, position, rating) values ('Dog', 'Mule', '200', '1');
            insert into Queries (query_name, result, position, rating) values ('Cat', 'Shirazi', '5', '2');
            insert into Queries (query_name, result, position, rating) values ('Cat', 'Siamese', '3', '3');
            insert into Queries (query_name, result, position, rating) values ('Cat', 'Sphynx', '7', '4');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Queries")
        print("\n", data_df)
        """
           query_name            result  position  rating
        0        Dog  Golden Retriever         1       5
        1        Dog   German Shepherd         2       5
        2        Dog              Mule       200       1
        3        Cat           Shirazi         5       2
        4        Cat           Siamese         3       3
        5        Cat            Sphynx         7       4
        """
    
    def test_query(self, pg_client):
        query = """
            SELECT q.query_name, 
                ROUND(
                    SUM(q.rating::numeric/q.position)/COUNT(q.query_name),
                    2
                ) AS quality,
                ROUND(
                    (COUNT(q.query_name) FILTER (WHERE q.rating < 3))::numeric * 100/COUNT(q.rating),
                    2
                ) AS poor_query_percentage
            FROM Queries q
            GROUP BY q.query_name
            ORDER BY quality DESC;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
