from PythonSandbox.utils.pg_client import PgClient

class TestGamePlayAnalysisIV:
    def test_setup(self, pg_client: PgClient):
        pg_client.execute("""
            DROP TABLE IF EXISTS Activity;

            Create table If Not Exists Activity (player_id int, device_id int, event_date date, games_played int);
            Truncate table Activity;
            insert into Activity (player_id, device_id, event_date, games_played) values ('1', '2', '2016-03-01', '5');
            insert into Activity (player_id, device_id, event_date, games_played) values ('1', '2', '2016-03-02', '6');
            insert into Activity (player_id, device_id, event_date, games_played) values ('2', '3', '2017-06-25', '1');
            insert into Activity (player_id, device_id, event_date, games_played) values ('3', '1', '2016-03-02', '0');
            insert into Activity (player_id, device_id, event_date, games_played) values ('3', '4', '2018-07-03', '5');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Activity")
        print("\n", data_df)
        """
            player_id  device_id  event_date  games_played
        0          1          2  2016-03-01             5
        1          1          2  2016-03-02             6
        2          2          3  2017-06-25             1
        3          3          1  2016-03-02             0
        4          3          4  2018-07-03             5
        """
    
    def test_query(self, pg_client):
        query = """
            SELECT 
                ROUND(
                    COUNT(cte.dayafter)::numeric/COUNT(DISTINCT b.player_id),
                    2
                ) AS fraction
            FROM Activity b
            LEFT JOIN (
                SELECT 
                    a.player_id,
                    MIN(a.event_date) + INTERVAL '1 day' AS dayafter
                FROM Activity a
                GROUP BY a.player_id
            ) cte
            ON b.player_id = cte.player_id AND b.event_date = cte.dayafter;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)

"""
    player_id  device_id  event_date  games_played  player_id  event_date  \
0          1          2  2016-03-01             5          1  2016-03-01   
1          1          2  2016-03-02             6          1  2016-03-02   
2          2          3  2017-06-25             1          2  2017-06-25   
3          3          1  2016-03-02             0          3  2016-03-02   
4          3          4  2018-07-03             5          3  2018-07-03   

  year_month  
0    2016-03  
1    2016-03  
2    2017-06  
3    2016-03  
4    2018-07  
"""