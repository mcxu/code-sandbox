class TestFindFollowersCount:
    def test_setup(self, pg_client):
        pg_client.execute("""
            DROP TABLE IF EXISTS Followers;

            Create table If Not Exists Followers(user_id int, follower_id int);
            Truncate table Followers;
            insert into Followers (user_id, follower_id) values ('0', '1');
            insert into Followers (user_id, follower_id) values ('1', '0');
            insert into Followers (user_id, follower_id) values ('2', '0');
            insert into Followers (user_id, follower_id) values ('2', '1');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Followers")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT 
                f.user_id,
                COUNT(f.follower_id) as followers_count
            FROM Followers f
            GROUP BY f.user_id
            ORDER BY f.user_id ASC;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)
